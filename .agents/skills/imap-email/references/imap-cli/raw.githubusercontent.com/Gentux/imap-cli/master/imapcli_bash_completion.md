<!--
source: https://raw.githubusercontent.com/Gentux/imap-cli/master/imapcli_bash_completion.sh
retrieved: 2026-04-26T21:03:50.473109+00:00
final_url: https://raw.githubusercontent.com/Gentux/imap-cli/master/imapcli_bash_completion.sh
content_type: text/plain
-->

_imapcli()
{
  local cur

  COMPREPLY=()
  cur=${COMP_WORDS[COMP_CWORD]}

  COMPREPLY=( $( compgen -W '$(imapcli --help | grep -e "^    [^-]" | cut -d" " -f5)' -- $cur ) )
}
complete -F _imapcli imapcli
