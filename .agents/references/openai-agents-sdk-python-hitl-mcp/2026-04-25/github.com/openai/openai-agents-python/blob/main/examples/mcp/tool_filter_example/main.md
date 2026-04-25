<!--
source: https://github.com/openai/openai-agents-python/blob/main/examples/mcp/tool_filter_example/main.py
retrieved: 2026-04-25T22:35:42.913413+00:00
final_url: https://github.com/openai/openai-agents-python/blob/main/examples/mcp/tool_filter_example/main.py
content_type: text/html
-->

# openai-agents-python/examples/mcp/tool_filter_example/main.py at main · openai/openai-agents-python · GitHub

[Skip to content](https://github.com/openai/openai-agents-python/blob/main/examples/mcp/tool_filter_example/main.py#start-of-content)

## Navigation Menu

Toggle navigation

[https://github.com/](https://github.com/)

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenai%2Fopenai-agents-python%2Fblob%2Fmain%2Fexamples%2Fmcp%2Ftool_filter_example%2Fmain.py)

Appearance settings

Search or jump to...

# Search code, repositories, users, issues, pull requests...

 Search 

Clear

[Search syntax tips](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax)

#  Provide feedback 

We read every piece of feedback, and take your input very seriously.

Include my email address so I can be contacted

 Cancel  Submit feedback 

#  Saved searches 

## Use saved searches to filter your results more quickly

Name

Query

 To see all available qualifiers, see our [documentation](https://docs.github.com/search-github/github-code-search/understanding-github-code-search-syntax) . 

 Cancel  Create saved search 

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenai%2Fopenai-agents-python%2Fblob%2Fmain%2Fexamples%2Fmcp%2Ftool_filter_example%2Fmain.py)

[Sign up](https://github.com/signup?ref_cta=Sign+up&ref_loc=header+logged+out&ref_page=%2F%3Cuser-name%3E%2F%3Crepo-name%3E%2Fblob%2Fshow&source=header-repo&source_repo=openai%2Fopenai-agents-python)

Appearance settings

Resetting focus

You signed in with another tab or window. Reload  to refresh your session. You signed out in another tab or window. Reload  to refresh your session. You switched accounts on another tab or window. Reload  to refresh your session. Dismiss alert

{{ message }}

[openai](https://github.com/openai) /[openai-agents-python](https://github.com/openai/openai-agents-python) Public

- [Notifications](https://github.com/login?return_to=%2Fopenai%2Fopenai-agents-python) You must be signed in to change notification settings

- [Fork 3.8k](https://github.com/login?return_to=%2Fopenai%2Fopenai-agents-python)

- 

[Star 25.1k](https://github.com/login?return_to=%2Fopenai%2Fopenai-agents-python)

[https://github.com/openai/openai-agents-python](https://github.com/openai/openai-agents-python)

## Files Expand file tree

main

/

# main.py

Copy path

Blame

More file actions

Blame

More file actions

## Latest commit

## History

[History](https://github.com/openai/openai-agents-python/commits/main/examples/mcp/tool_filter_example/main.py)

[https://github.com/openai/openai-agents-python/commits/main/examples/mcp/tool_filter_example/main.py](https://github.com/openai/openai-agents-python/commits/main/examples/mcp/tool_filter_example/main.py) History

75 lines (64 loc) · 2.77 KB

main

/

# main.py

Top

## File metadata and controls

- 

Code

- 

Blame

75 lines (64 loc) · 2.77 KB

[Raw](https://github.com/openai/openai-agents-python/raw/refs/heads/main/examples/mcp/tool_filter_example/main.py)

Copy raw file

Download raw file

Open symbols panel

Edit and raw actions

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

25

26

27

28

29

30

31

32

33

34

35

36

37

38

39

40

41

42

43

44

45

46

47

48

49

50

51

52

53

54

55

56

57

58

59

60

61

62

63

64

65

66

67

68

69

70

71

72

73

74

75

import asyncio

import os

import shutil

from typing import Any , cast

from agents import Agent , Runner , gen_trace_id , trace

from agents . mcp import MCPServerStdio

from agents . mcp . util import create_static_tool_filter

async def run_with_auto_approval (agent : Agent [Any ], message : str ) -> str | None :

"""Run and auto-approve interruptions."""

result = await Runner . run (agent , message )

while result . interruptions :

state = result . to_state ()

for interruption in result . interruptions :

print (f"Approving a tool call... (name: { interruption . name } )" )

state . approve (interruption , always_approve = True )

result = await Runner . run (agent , state )

return cast (str | None , result . final_output )

async def main ():

current_dir = os . path . dirname (os . path . abspath (__file__ ))

samples_dir = os . path . join (current_dir , "sample_files" )

target_path = os . path . join (samples_dir , "test.txt" )

async with MCPServerStdio (

name = "Filesystem Server with filter" ,

params = {

"command" : "npx" ,

"args" : ["-y" , "@modelcontextprotocol/server-filesystem" , samples_dir ],

"cwd" : samples_dir ,

 },

require_approval = "always" ,

tool_filter = create_static_tool_filter (

allowed_tool_names = ["read_file" , "list_directory" ],

blocked_tool_names = ["write_file" ],

 ),

 ) as server :

agent = Agent (

name = "MCP Assistant" ,

instructions = (

"Use only the available filesystem tools. "

"All file paths should be absolute paths inside the allowed directory. "

"If a user asks for an action that requires an unavailable tool, "

"explicitly explain that it is blocked by the tool filter."

 ),

mcp_servers = [server ],

 )

trace_id = gen_trace_id ()

with trace (workflow_name = "MCP Tool Filter Example" , trace_id = trace_id ):

print (f"View trace: https://platform.openai.com/traces/trace?trace_id= { trace_id } \n " )

result = await run_with_auto_approval (

agent , f"List the files in this allowed directory: { samples_dir } "

 )

print (result )

blocked_result = await run_with_auto_approval (

agent ,

 (

f'Create a file at " { target_path } " with the text "hello". '

"If you cannot, explain that write operations are blocked by the tool filter."

 ),

 )

print (" \n Attempting to write a file (should be blocked):" )

print (blocked_result )

if __name__ == "__main__" :

if not shutil . which ("npx" ):

raise RuntimeError ("npx is required. Install it with `npm install -g npx`." )

asyncio . run (main ())

 You can’t perform that action at this time.
