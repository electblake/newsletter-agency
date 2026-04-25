<!--
source: https://github.com/openai/openai-agents-python/blob/main/examples/agent_patterns/human_in_the_loop.py
retrieved: 2026-04-25T22:35:40.771721+00:00
final_url: https://github.com/openai/openai-agents-python/blob/main/examples/agent_patterns/human_in_the_loop.py
content_type: text/html
-->

# openai-agents-python/examples/agent_patterns/human_in_the_loop.py at main · openai/openai-agents-python · GitHub

[Skip to content](https://github.com/openai/openai-agents-python/blob/main/examples/agent_patterns/human_in_the_loop.py#start-of-content)

## Navigation Menu

Toggle navigation

[https://github.com/](https://github.com/)

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenai%2Fopenai-agents-python%2Fblob%2Fmain%2Fexamples%2Fagent_patterns%2Fhuman_in_the_loop.py)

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

[Sign in](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fopenai%2Fopenai-agents-python%2Fblob%2Fmain%2Fexamples%2Fagent_patterns%2Fhuman_in_the_loop.py)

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

# human_in_the_loop.py

Copy path

Blame

More file actions

Blame

More file actions

## Latest commit

## History

[History](https://github.com/openai/openai-agents-python/commits/main/examples/agent_patterns/human_in_the_loop.py)

[https://github.com/openai/openai-agents-python/commits/main/examples/agent_patterns/human_in_the_loop.py](https://github.com/openai/openai-agents-python/commits/main/examples/agent_patterns/human_in_the_loop.py) History

137 lines (101 loc) · 3.9 KB

main

/

# human_in_the_loop.py

Top

## File metadata and controls

- 

Code

- 

Blame

137 lines (101 loc) · 3.9 KB

[Raw](https://github.com/openai/openai-agents-python/raw/refs/heads/main/examples/agent_patterns/human_in_the_loop.py)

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

"""Human-in-the-loop example with tool approval.

This example demonstrates how to:

1. Define tools that require approval before execution

2. Handle interruptions when tool approval is needed

3. Serialize/deserialize run state to continue execution later

4. Approve or reject tool calls based on user input

"""

import asyncio

import json

from pathlib import Path

from agents import Agent , Runner , RunState , function_tool

from examples . auto_mode import confirm_with_fallback

@ function_tool

async def get_weather (city : str ) -> str :

"""Get the weather for a given city.

 Args:

 city: The city to get weather for.

 Returns:

 Weather information for the city.

 """

return f"The weather in { city }  is sunny"

async def _needs_temperature_approval (_ctx , params , _call_id ) -> bool :

"""Check if temperature tool needs approval."""

return "Oakland" in params . get ("city" , "" )

@ function_tool (

# Dynamic approval: only require approval for Oakland

needs_approval = _needs_temperature_approval

)

async def get_temperature (city : str ) -> str :

"""Get the temperature for a given city.

 Args:

 city: The city to get temperature for.

 Returns:

 Temperature information for the city.

 """

return f"The temperature in { city }  is 20° Celsius"

# Main agent with tool that requires approval

agent = Agent (

name = "Weather Assistant" ,

instructions = (

"You are a helpful weather assistant. "

"Answer questions about weather and temperature using the available tools."

 ),

tools = [get_weather , get_temperature ],

)

RESULT_PATH = Path (".cache/agent_patterns/human_in_the_loop/result.json" )

async def confirm (question : str ) -> bool :

"""Prompt user for yes/no confirmation.

 Args:

 question: The question to ask.

 Returns:

 True if user confirms, False otherwise.

 """

return confirm_with_fallback (f" { question }  (y/n): " , default = True )

async def main ():

"""Run the human-in-the-loop example."""

result = await Runner . run (

agent ,

"What is the weather and temperature in Oakland?" ,

 )

has_interruptions = len (result . interruptions ) > 0

while has_interruptions :

print (" \n " + "=" * 80 )

print ("Run interrupted - tool approval required" )

print ("=" * 80 )

# Storing state to file (demonstrating serialization)

state = result . to_state ()

state_json = state . to_json ()

RESULT_PATH . parent . mkdir (parents = True , exist_ok = True )

with RESULT_PATH . open ("w" ) as f :

json . dump (state_json , f , indent = 2 )

print (f"State saved to { RESULT_PATH } " )

# From here on you could run things on a different thread/process

# Reading state from file (demonstrating deserialization)

print (f"Loading state from { RESULT_PATH } " )

with RESULT_PATH . open () as f :

stored_state_json = json . load (f )

state = await RunState . from_json (agent , stored_state_json )

# Process each interruption

for interruption in result . interruptions :

print (" \n Tool call details:" )

print (f" Agent: { interruption . agent . name } " )

print (f" Tool: { interruption . name } " )

print (f" Arguments: { interruption . arguments } " )

confirmed = await confirm (" \n Do you approve this tool call?" )

if confirmed :

print (f"✓ Approved: { interruption . name } " )

state . approve (interruption )

else :

print (f"✗ Rejected: { interruption . name } " )

state . reject (interruption )

# Resume execution with the updated state

print (" \n Resuming agent execution..." )

result = await Runner . run (agent , state )

has_interruptions = len (result . interruptions ) > 0

print (" \n " + "=" * 80 )

print ("Final Output:" )

print ("=" * 80 )

print (result . final_output )

if __name__ == "__main__" :

asyncio . run (main ())

 You can’t perform that action at this time.
