<!--
source: https://github.com/openai/openai-agents-python/blob/main/examples/mcp/get_all_mcp_tools_example/main.py
retrieved: 2026-04-25T22:35:42.202255+00:00
final_url: https://github.com/openai/openai-agents-python/blob/main/examples/mcp/get_all_mcp_tools_example/main.py
content_type: text/html
-->

# openai-agents-python/examples/mcp/get_all_mcp_tools_example/main.py at main · openai/openai-agents-python · GitHub

[Skip to content](https://github.com/openai/openai-agents-python/blob/main/examples/mcp/get_all_mcp_tools_example/main.py#start-of-content)

## Navigation Menu

Toggle navigation

[https://github.com/](https://github.com/)

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenai%2Fopenai-agents-python%2Fblob%2Fmain%2Fexamples%2Fmcp%2Fget_all_mcp_tools_example%2Fmain.py)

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

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenai%2Fopenai-agents-python%2Fblob%2Fmain%2Fexamples%2Fmcp%2Fget_all_mcp_tools_example%2Fmain.py)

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

[History](https://github.com/openai/openai-agents-python/commits/main/examples/mcp/get_all_mcp_tools_example/main.py)

[https://github.com/openai/openai-agents-python/commits/main/examples/mcp/get_all_mcp_tools_example/main.py](https://github.com/openai/openai-agents-python/commits/main/examples/mcp/get_all_mcp_tools_example/main.py) History

137 lines (117 loc) · 5.46 KB

main

/

# main.py

Top

## File metadata and controls

- 

Code

- 

Blame

137 lines (117 loc) · 5.46 KB

[Raw](https://github.com/openai/openai-agents-python/raw/refs/heads/main/examples/mcp/get_all_mcp_tools_example/main.py)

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

76

77

78

79

80

81

82

83

84

85

86

87

88

89

90

91

92

93

94

95

96

97

98

99

100

101

102

103

104

105

106

107

108

109

110

111

112

113

114

115

116

117

118

119

120

121

122

123

124

125

126

127

128

129

130

131

132

133

134

135

136

137

import asyncio

import os

import shutil

from typing import Any

from agents import Agent , Runner , gen_trace_id , trace

from agents . mcp import MCPServer , MCPServerStdio

from agents . mcp . util import MCPUtil , create_static_tool_filter

from agents . run_context import RunContextWrapper

from examples . auto_mode import confirm_with_fallback , is_auto_mode

async def list_tools (server : MCPServer , * , convert_to_strict : bool ) -> list [Any ]:

"""Fetch all MCP tools from the server."""

run_context : RunContextWrapper [dict [str , str ]] = RunContextWrapper (context = {})

agent = Agent (name = "ToolFetcher" , instructions = "Prefetch MCP tools." , mcp_servers = [server ])

return await MCPUtil . get_all_function_tools (

 [server ],

convert_schemas_to_strict = convert_to_strict ,

run_context = run_context ,

agent = agent ,

 )

def prompt_user_approval (interruption_name : str ) -> bool :

"""Ask the user to approve a tool call and return the decision."""

if is_auto_mode ():

return confirm_with_fallback (

f"Approve tool call ' { interruption_name } '? (y/n): " ,

default = True ,

 )

while True :

user_input = input (f"Approve tool call ' { interruption_name } '? (y/n): " ). strip (). lower ()

if user_input == "y" :

return True

if user_input == "n" :

return False

print ("Please enter 'y' or 'n'." )

async def resolve_interruptions (agent : Agent , result : Any ) -> Any :

"""Prompt for approvals until no interruptions remain."""

current_result = result

while current_result . interruptions :

state = current_result . to_state ()

# Human in the loop: prompt for approval on each tool call.

for interruption in current_result . interruptions :

if prompt_user_approval (interruption . name ):

print (f"Approving a tool call... (name: { interruption . name } )" )

state . approve (interruption )

else :

print (f"Rejecting a tool call... (name: { interruption . name } )" )

state . reject (interruption )

current_result = await Runner . run (agent , state )

return current_result

async def main ():

current_dir = os . path . dirname (os . path . abspath (__file__ ))

samples_dir = os . path . join (current_dir , "sample_files" )

blocked_path = os . path . join (samples_dir , "test.txt" )

async with MCPServerStdio (

name = "Filesystem Server" ,

params = {

"command" : "npx" ,

"args" : ["-y" , "@modelcontextprotocol/server-filesystem" , samples_dir ],

"cwd" : samples_dir ,

 },

require_approval = { "always" : { "tool_names" : ["read_text_file" ]}},

 ) as server :

trace_id = gen_trace_id ()

with trace (workflow_name = "MCP get_all_mcp_tools Example" , trace_id = trace_id ):

print (f"View trace: https://platform.openai.com/traces/trace?trace_id= { trace_id } \n " )

print ("=== Fetching all tools with strict schemas ===" )

all_tools = await list_tools (server , convert_to_strict = True )

print (f"Found { len (all_tools ) }  tool(s):" )

for tool in all_tools :

description = getattr (tool , "description" , "" ) or ""

print (f"- { tool . name } : { description } " )

# Build an agent that uses the prefetched tools instead of mcp_servers.

prefetched_agent = Agent (

name = "Prefetched MCP Assistant" ,

instructions = (

"Use the prefetched tools to help with file questions. "

"When using path arguments, prefer absolute paths in the allowed directory."

 ),

tools = all_tools ,

 )

message =  (

f"List files in this allowed directory: { samples_dir } . "

"Then read one of those files."

 )

print (f" \n Running: { message } \n " )

result = await Runner . run (prefetched_agent , message )

result = await resolve_interruptions (prefetched_agent , result )

print (result . final_output )

# Apply a static tool filter and refetch tools.

server . tool_filter = create_static_tool_filter (

allowed_tool_names = ["read_file" , "list_directory" ]

 )

filtered_tools = await list_tools (server , convert_to_strict = False )

print (" \n === After applying tool filter ===" )

print (f"Found { len (filtered_tools ) }  tool(s):" )

for tool in filtered_tools :

print (f"- { tool . name } " )

filtered_agent = Agent (

name = "Filtered MCP Assistant" ,

instructions = (

"Use the filtered tools to respond. "

"If a request requires a missing tool, explain that the capability is not "

"available."

 ),

tools = filtered_tools ,

 )

blocked_message =  (

f'Create a file named " { blocked_path } " with the text "hello". '

"If the available tools cannot create files, explain that clearly."

 )

print (f" \n Running: { blocked_message } \n " )

filtered_result = await Runner . run (filtered_agent , blocked_message )

filtered_result = await resolve_interruptions (filtered_agent , filtered_result )

print (filtered_result . final_output )

if __name__ == "__main__" :

if not shutil . which ("npx" ):

raise RuntimeError ("npx is required. Install it with `npm install -g npx`." )

asyncio . run (main ())

 You can’t perform that action at this time.
