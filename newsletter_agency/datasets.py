"""Dataset registry and provider loaders for synthetic data seed corpora."""

from __future__ import annotations

import json
import shutil
from copy import deepcopy
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import Any


MANIFEST_RESOURCE = "datasets.json"


class DatasetManifestError(RuntimeError):
    """Raised when the bundled dataset manifest is invalid or unavailable."""


class DatasetProviderError(RuntimeError):
    """Raised when a dataset provider SDK is missing or cannot satisfy a request."""


class UnknownDatasetError(KeyError):
    """Raised when a dataset id is not registered in the manifest."""


@dataclass(frozen=True)
class DownloadResult:
    """Provider-neutral metadata returned by download_dataset."""

    dataset_id: str
    provider: str
    dataset_ref: str
    path: str | None = None
    cache_dir: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "dataset_id": self.dataset_id,
            "provider": self.provider,
            "dataset_ref": self.dataset_ref,
            "path": self.path,
            "cache_dir": self.cache_dir,
        }


def manifest_path() -> Path:
    """Return the bundled manifest path when it is filesystem-backed."""

    resource = resources.files(__package__).joinpath(MANIFEST_RESOURCE)
    return Path(str(resource))


def load_manifest() -> dict[str, Any]:
    """Load the bundled dataset manifest as a dictionary."""

    try:
        with resources.files(__package__).joinpath(MANIFEST_RESOURCE).open(
            "r",
            encoding="utf-8",
        ) as handle:
            manifest = json.load(handle)
    except FileNotFoundError as exc:
        raise DatasetManifestError(f"Missing bundled {MANIFEST_RESOURCE}") from exc
    except json.JSONDecodeError as exc:
        raise DatasetManifestError(f"Invalid bundled {MANIFEST_RESOURCE}: {exc}") from exc

    if not isinstance(manifest.get("datasets"), list):
        raise DatasetManifestError("Dataset manifest must contain a datasets list")

    return manifest


def list_available(
    *,
    provider: str | None = None,
    kind: str | None = None,
    enabled: bool | None = True,
) -> list[dict[str, Any]]:
    """List registered dataset entries, optionally filtered by provider/kind/enabled."""

    entries = load_manifest()["datasets"]
    filtered: list[dict[str, Any]] = []
    for entry in entries:
        if provider is not None and entry.get("provider") != provider:
            continue
        if enabled is not None and bool(entry.get("enabled", True)) is not enabled:
            continue
        if kind is not None and kind not in entry.get("kind", []):
            continue
        filtered.append(deepcopy(entry))
    return filtered


def get_dataset(dataset_id: str) -> dict[str, Any]:
    """Return one dataset manifest entry by id."""

    for entry in load_manifest()["datasets"]:
        if entry.get("id") == dataset_id:
            return deepcopy(entry)
    raise UnknownDatasetError(dataset_id)


def load_dataset(dataset_id: str, **overrides: Any) -> Any:
    """Load a registered dataset through its configured provider SDK.

    Hugging Face entries return the object from `datasets.load_dataset`.
    Kaggle entries return the object from `kagglehub.load_dataset` using the
    Hugging Face adapter, so callers can normalize both providers similarly.
    """

    entry = get_dataset(dataset_id)
    provider = entry.get("provider")

    if provider == "huggingface":
        return _load_huggingface_dataset(entry, **overrides)
    if provider == "kaggle":
        return _load_kaggle_dataset(entry, **overrides)

    raise DatasetProviderError(f"Unsupported dataset provider: {provider!r}")


def download_dataset(
    dataset_id: str,
    *,
    cache_dir: str | Path | None = None,
    force_download: bool = False,
) -> dict[str, Any]:
    """Download or prepare a registered dataset through its provider SDK."""

    entry = get_dataset(dataset_id)
    provider = entry.get("provider")

    if provider == "huggingface":
        return _download_huggingface_dataset(
            entry,
            cache_dir=cache_dir,
            force_download=force_download,
        ).to_dict()
    if provider == "kaggle":
        return _download_kaggle_dataset(
            entry,
            force_download=force_download,
        ).to_dict()

    raise DatasetProviderError(f"Unsupported dataset provider: {provider!r}")


def delete_dataset(
    dataset_id: str,
    *,
    path: str | Path | None = None,
    missing_ok: bool = True,
) -> dict[str, Any]:
    """Delete local cached data for a registered dataset.

    For Hugging Face datasets, this removes the prepared dataset cache directory
    identified by `datasets.load_dataset_builder`. For Kaggle datasets, pass the
    downloaded path returned by `download_dataset`; KaggleHub does not expose a
    stable public cache-delete API across versions.
    """

    entry = get_dataset(dataset_id)
    provider = entry.get("provider")

    if path is not None:
        target = Path(path).expanduser().resolve()
        _delete_path(target, missing_ok=missing_ok)
        return {
            "dataset_id": dataset_id,
            "provider": provider,
            "deleted": True,
            "path": str(target),
        }

    if provider == "huggingface":
        deleted_path = _delete_huggingface_dataset_cache(entry, missing_ok=missing_ok)
        return {
            "dataset_id": dataset_id,
            "provider": provider,
            "deleted": deleted_path is not None,
            "path": str(deleted_path) if deleted_path else None,
        }

    if provider == "kaggle":
        raise DatasetProviderError(
            "Kaggle cache deletion requires path=... from download_dataset()."
        )

    raise DatasetProviderError(f"Unsupported dataset provider: {provider!r}")


def _load_huggingface_dataset(entry: dict[str, Any], **overrides: Any) -> Any:
    datasets = _import_datasets()
    kwargs = _huggingface_load_kwargs(entry, overrides)
    dataset_ref = _dataset_ref(entry)
    config = kwargs.pop("config", None)
    if config:
        return datasets.load_dataset(dataset_ref, config, **kwargs)
    return datasets.load_dataset(dataset_ref, **kwargs)


def _download_huggingface_dataset(
    entry: dict[str, Any],
    *,
    cache_dir: str | Path | None,
    force_download: bool,
) -> DownloadResult:
    datasets = _import_datasets()
    dataset_ref = _dataset_ref(entry)
    config = _config_name(entry)
    builder = (
        datasets.load_dataset_builder(dataset_ref, config)
        if config
        else datasets.load_dataset_builder(dataset_ref)
    )

    download_config = datasets.DownloadConfig(
        cache_dir=str(cache_dir) if cache_dir is not None else None,
        force_download=force_download,
    )
    builder.download_and_prepare(download_config=download_config)

    return DownloadResult(
        dataset_id=entry["id"],
        provider="huggingface",
        dataset_ref=dataset_ref,
        cache_dir=str(builder.cache_dir),
    )


def _delete_huggingface_dataset_cache(
    entry: dict[str, Any],
    *,
    missing_ok: bool,
) -> Path | None:
    datasets = _import_datasets()
    dataset_ref = _dataset_ref(entry)
    config = _config_name(entry)
    builder = (
        datasets.load_dataset_builder(dataset_ref, config)
        if config
        else datasets.load_dataset_builder(dataset_ref)
    )
    target = Path(str(builder.cache_dir)).expanduser().resolve()
    if not target.exists():
        if missing_ok:
            return None
        raise FileNotFoundError(target)
    _delete_path(target, missing_ok=missing_ok)
    return target


def _load_kaggle_dataset(entry: dict[str, Any], **overrides: Any) -> Any:
    kagglehub = _import_kagglehub()
    adapter = _kaggle_hf_adapter()
    loader = entry.get("loader", {})
    file_path = overrides.pop("file_path", loader.get("file_path", ""))
    call_kwargs = dict(loader.get("hf_kwargs", {}))
    call_kwargs.update(overrides)

    load_fn = getattr(kagglehub, "load_dataset", None) or getattr(
        kagglehub,
        "dataset_load",
        None,
    )
    if load_fn is None:
        raise DatasetProviderError(
            "Installed kagglehub does not expose load_dataset or dataset_load."
        )

    return load_fn(adapter, _dataset_ref(entry), file_path, **call_kwargs)


def _download_kaggle_dataset(
    entry: dict[str, Any],
    *,
    force_download: bool,
) -> DownloadResult:
    kagglehub = _import_kagglehub()
    download_fn = getattr(kagglehub, "dataset_download", None)
    if download_fn is None:
        raise DatasetProviderError("Installed kagglehub does not expose dataset_download.")

    dataset_ref = _dataset_ref(entry)
    try:
        path = download_fn(dataset_ref, force_download=force_download)
    except TypeError:
        path = download_fn(dataset_ref)

    return DownloadResult(
        dataset_id=entry["id"],
        provider="kaggle",
        dataset_ref=dataset_ref,
        path=str(path),
    )


def _huggingface_load_kwargs(
    entry: dict[str, Any],
    overrides: dict[str, Any],
) -> dict[str, Any]:
    kwargs = dict(overrides)
    kwargs.setdefault("split", entry.get("split"))
    kwargs.setdefault("streaming", entry.get("streaming"))
    kwargs.setdefault("config", _config_name(entry))
    return {key: value for key, value in kwargs.items() if value is not None}


def _config_name(entry: dict[str, Any]) -> str | None:
    config = entry.get("config")
    return str(config) if config else None


def _dataset_ref(entry: dict[str, Any]) -> str:
    provider = entry.get("provider")
    if provider == "kaggle":
        return str(entry.get("kaggle_ref") or entry.get("dataset_ref"))
    if provider == "huggingface":
        return str(entry.get("repo_id") or entry.get("dataset_ref"))
    return str(entry.get("dataset_ref"))


def _delete_path(target: Path, *, missing_ok: bool) -> None:
    if not target.exists():
        if missing_ok:
            return
        raise FileNotFoundError(target)
    if target.is_dir():
        shutil.rmtree(target)
    else:
        target.unlink()


def _import_datasets() -> Any:
    try:
        import datasets
    except ImportError as exc:
        raise DatasetProviderError(
            "The Hugging Face datasets package is required. Install `datasets`."
        ) from exc
    return datasets


def _import_kagglehub() -> Any:
    try:
        import kagglehub
    except ImportError as exc:
        raise DatasetProviderError(
            "The Kaggle provider requires `kagglehub[hf-datasets]`."
        ) from exc
    return kagglehub


def _kaggle_hf_adapter() -> Any:
    try:
        from kagglehub import KaggleDatasetAdapter
    except ImportError as exc:
        raise DatasetProviderError(
            "The Kaggle Hugging Face adapter requires `kagglehub[hf-datasets]`."
        ) from exc
    return KaggleDatasetAdapter.HUGGING_FACE

