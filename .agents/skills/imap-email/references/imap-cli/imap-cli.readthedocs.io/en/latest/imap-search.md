<!--
source: https://imap-cli.readthedocs.io/en/latest/imap-search.html
retrieved: 2026-04-26T21:03:47.640588+00:00
final_url: https://imap-cli.readthedocs.io/en/latest/imap-search.html
content_type: text/markdown
-->

* [Docs](https://imap-cli.readthedocs.io/en/latest/index.html) »
* Search
* [ Edit on GitHub](https://github.com/Gentux/imap-cli/blob/master/docs/imap-search.rst)

---

# Search[¶](#search "Permalink to this headline")

This module aim to provide all search options available in IMAP protocoles without having to read the entire IMAP RFC.

For now, you can do following searches

* Simple listing of all mails
* Search by tag
* Search by flag
* Search full text in mails body
* search by subject
* search by mail adresse, in _bcc_, _cc_, _from_ or _to_ header fields
* search by date, _before_, _after_ or _on_ a particular date
* search by header, given a pair of haeder name and header value to search
* search by size, _larger_ or _smaller_ than given value

Moreover, a few logical combination of the above

* Not
* Or
