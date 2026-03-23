<!-- gemini model and use it in openai client -->
https://ai.google.dev/gemini-api/docs/openai (gemeni models in open AI code)
model=gpt-4.1-mini/gpt-5 #############################
audio_odel=gpt-4o-mini-tts #############################
https://aistudio.google.com/prompts/new_chat?model=gemini-2.5-flash (gemeni models)
text-embadding-model=text-embedding-3-large #############################

<!-- docker set up and map with ollama -->
install docker desktop as per system specific
docker --version
docker run ollama/ollama
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama (this will volumn the port and expose this)
docker pull ghcr.io/open-webui/open-webui:main
docker run -d -p 3000:8080 -v open-webui:/app/backend/data --name open-webui ghcr.io/open-webui/open-webui:main

<!-- ollama setup -->
goto ollama search model copy link then(https://ollama.com/library/gemma2)
goto openwebui [setting/admin](http://localhost:3000/admin/settings/models)
manage past link in pull model then download
ollama-model=gemma2:2b (can change what ever u want) #############################

<!-- fast api -->
pip install "fastapi[standard]"
fastapi dev server.py

<!-- hugging face -->
https://huggingface.co/
set up huggin face account(its similar to github but the diff is it stores models)
https://huggingface.co/google/gemma-3-4b-it (model can change ur prefrence)
https://huggingface.co/docs/huggingface_hub/guides/cli
hugging-model=google/gemma-3-4b-it #############################
pip install -U "huggingface_hub"
hf auth login

get token from web app and paste it(generate token in hugging face application------settings/accesstoken/createtoken - permission write)

pip install transformers
pip install tourch

<!-- agentic ai support -->
generally what agentic will do is with help of LLM and tool(custom function) give current data
pip install requests
pip install pydantic

<!-- rag vector db in docker -->
docker-compose.yml file
services:
  vector-db:
    image: qdrant/qdrant
    ports:
      - "6333:6333"

docker compose up -d (add -d to run in background)

pip install -qU langchain-community pypdf <!--used to split pdf to pages-->
pip install -qU langchain-test-splitters  <!--used to split pages to text chunks-->
pip install -qU langchain-openai <!--used for vector embadding-->
pip install -qU langchain-qdrant <!--used for vector DB-->

<!-- rag queue -->
docker-compose.yml file
services:
  valkey:
    image: valkey/valkey
    ports:
     - "6379:6379"

docker compose up -d (add -d to run in background)

pip install rq
export OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES
rq worker (run in new terminal)

<!-- langgraph setup -->

<!-- langgraph mongodb for checkpoint storage -->
docker-compose.yml
services:
  mongodb:
    image: mongo
    ports:
      - "27017:27017"
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: admin
    volumes:
      - mongodb_data:/data/db

volumes:
  mongodb_data:
  
docker compose up -d (add -d to run in background)

pip install -U pymongo langgraph langgraph-checkpoint-mongodb


<!-- memoai for ory for ai -->
pip install mem0ai
model=text-embedding-3-small #############################
model=gpt-4.1 #############################

docker-compose.yml file
services:
  vector-db:
    image: qdrant/qdrant
    ports:
      - "6333:6333"

docker compose up -d (add -d to run in background)

<!-- neo4j graph memory -->
https://console.neo4j.io/
pip install langchain-neo4j
pip install rank-bm25

<!-- voice agent ai -->
STT --> LLM --> TTS
pip install pyaudio
pip install SpeechRecognition
pip install openai[voice_helpers]


<!-- agent sdk setup and usage -->
pip install openai-agent
