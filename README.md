# introduction

very simple production ready application with vercel


# NOTE:

in addition to packages in requirements.txt, you will need to install node.js

```
curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash 
```
Verify
```
node --version
npm --version
```
# How to test this app locally:
First, you need to provide openai api key:
```
export OPENAI_API_KEY=...
```
check .env file for values of the open ai key, and paste it to the ...

```
uvicorn instant:app --reload --port 8009
```
check from termimal:
```
curl -i http://127.0.0.1:8000/
```
or just paste the url into the web browser
