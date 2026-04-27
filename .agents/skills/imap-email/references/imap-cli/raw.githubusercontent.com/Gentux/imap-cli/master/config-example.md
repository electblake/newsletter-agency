<!--
source: https://raw.githubusercontent.com/Gentux/imap-cli/master/config-example.ini
retrieved: 2026-04-26T21:03:50.214953+00:00
final_url: https://raw.githubusercontent.com/Gentux/imap-cli/master/config-example.ini
content_type: text/plain
-->

[imap]
hostname = imap.example.org
username = username
password = secret
ssl = True

[display]
format_list =
    ID:         {uid}
    Flags:      {flags}
    From:       {from}
    To:         {to}
    Date:       {date}
    Subject:    {subject}
format_thread = {uid} {subject} <<< FROM {from}
format_status = {directory:>20} : {count:>5} Mails - {unseen:>5} Unseen - {recent:>5} Recent
limit = 10

[trash]
# delete method can be : MOVE_TO_TRASH, FLAG or EXPUNGE
delete_method = MOVE_TO_TRASH
trash_directory = Trash
