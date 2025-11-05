# OpenAI Python Library

The OpenAI Python library provides convenient access to the OpenAI REST API from any Python 3.8+ application. It offers both synchronous and asynchronous clients powered by httpx, with full type definitions for all request parameters and response fields. The library is generated from OpenAI's OpenAPI specification using Stainless, ensuring consistency with the official API. Current version is 2.6.1 (released October 2024).

The library supports all major OpenAI APIs including the new Responses API for text generation with structured output parsing, Chat Completions, Embeddings, Audio (text-to-speech, transcriptions with diarization support, and translations), Image generation, Fine-tuning, Vector Stores, Assistants, Realtime WebSocket connections, File management, Batch processing, Moderation, Conversations, Evals, Containers, Videos, and the beta Chatkit API. It includes automatic pagination, streaming support, retry handling with exponential backoff, webhook verification, input token counting for cost estimation, and comprehensive error handling with specific exception types for different API status codes. Recent additions include support for Python 3.14, comparison filters (in/not in), realtime calls, MCP tool support with approval requests, and the new responses.parse() method for structured outputs.

## API Reference

### Client Initialization

Initialize the OpenAI client with your API key for making API requests.

```python
import os
from openai import OpenAI, AsyncOpenAI

# Synchronous client - API key from environment variable
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    organization="org-xxx",  # Optional
    project="proj-xxx",  # Optional
    timeout=20.0,  # Optional: default is 10 minutes
    max_retries=2,  # Optional: default is 2
)

# Async client
async_client = AsyncOpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)

# Azure OpenAI client
from openai import AzureOpenAI

azure_client = AzureOpenAI(
    api_version="2023-07-01-preview",
    azure_endpoint="https://example-endpoint.openai.azure.com",
    api_key=os.environ.get("AZURE_OPENAI_API_KEY"),
)
```

### Responses API - Text Generation

Generate text responses using the new Responses API with instructions and input.

```python
from openai import OpenAI

client = OpenAI()

# Basic text generation
response = client.responses.create(
    model="gpt-4o",
    instructions="You are a coding assistant that talks like a pirate.",
    input="How do I check if a Python object is an instance of a class?",
)
print(response.output_text)

# With error handling
try:
    response = client.responses.create(
        model="gpt-4o-mini",
        input="Explain quantum computing in simple terms.",
    )
    print(response.output_text)
    print(f"Request ID: {response._request_id}")
except Exception as e:
    print(f"Error: {e}")
```

### Chat Completions API

Generate chat completions using the standard Chat Completions API with message history.

```python
from openai import OpenAI

client = OpenAI()

# Standard chat completion
completion = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "developer", "content": "Talk like a pirate."},
        {"role": "user", "content": "How do I check if a Python object is an instance of a class?"},
    ],
)
print(completion.choices[0].message.content)

# With response format (JSON mode)
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Generate a JSON with name and age fields"}
    ],
    response_format={"type": "json_object"},
)
print(response.choices[0].message.content)
```

### Streaming Responses

Stream text generation responses in real-time for lower latency.

```python
from openai import OpenAI

client = OpenAI()

# Stream responses
stream = client.responses.create(
    model="gpt-4o",
    input="Write a bedtime story about a unicorn.",
    stream=True,
)

for event in stream:
    print(event)

# Stream chat completions
stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Write a poem about Python programming."}
    ],
    stream=True,
)

for chunk in stream:
    if chunk.choices:
        print(chunk.choices[0].delta.content or "", end="", flush=True)
print()
```

### Async Streaming

Use async/await patterns for concurrent operations and streaming.

```python
import asyncio
from openai import AsyncOpenAI

async def main():
    client = AsyncOpenAI()

    # Async streaming
    stream = await client.responses.create(
        model="gpt-4o",
        input="Explain the theory of relativity.",
        stream=True,
    )

    async for event in stream:
        if event.type == "response.output_text.delta":
            print(event.delta, flush=True, end="")

    # Non-streaming async
    response = await client.responses.create(
        model="gpt-4o-mini",
        input="What is the capital of France?",
    )
    print(response.output_text)

asyncio.run(main())
```

### Structured Outputs with Streaming

Generate structured responses using Pydantic models with streaming support.

```python
from typing import List
from pydantic import BaseModel
from openai import OpenAI

class Step(BaseModel):
    explanation: str
    output: str

class MathResponse(BaseModel):
    steps: List[Step]
    final_answer: str

client = OpenAI()

# Streaming with structured output
with client.responses.stream(
    input="solve 8x + 31 = 2",
    model="gpt-4o-2024-08-06",
    text_format=MathResponse,
) as stream:
    for event in stream:
        if "output_text" in event.type:
            print(event)

# Get final structured response
final_response = stream.get_final_response()
print(f"Answer: {final_response.output_text}")

# Parse structured output (non-streaming)
response = client.responses.parse(
    input="solve 8x + 31 = 2",
    model="gpt-4o-2024-08-06",
    text_format=MathResponse,
)

# Access parsed content
message = response.output[0]
assert message.type == "message"

text = message.content[0]
assert text.type == "output_text"

if text.parsed:
    print(f"Answer: {text.parsed.final_answer}")
```

### Vision - Image Input

Process images along with text input for multimodal understanding.

```python
import base64
from openai import OpenAI

client = OpenAI()

# With image URL
img_url = "https://upload.wikimedia.org/wikipedia/commons/thumb/d/d5/2023_06_08_Raccoon1.jpg/1599px-2023_06_08_Raccoon1.jpg"

response = client.responses.create(
    model="gpt-4o-mini",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What is in this image?"},
                {"type": "input_image", "image_url": img_url},
            ],
        }
    ],
)
print(response.output_text)

# With base64 encoded image
with open("path/to/image.png", "rb") as image_file:
    b64_image = base64.b64encode(image_file.read()).decode("utf-8")

response = client.responses.create(
    model="gpt-4o-mini",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "Describe this image"},
                {"type": "input_image", "image_url": f"data:image/png;base64,{b64_image}"},
            ],
        }
    ],
)
```

### Embeddings

Create vector embeddings for text data for semantic search and similarity.

```python
from openai import OpenAI

client = OpenAI()

# Single text embedding
response = client.embeddings.create(
    model="text-embedding-3-small",
    input="The quick brown fox jumps over the lazy dog",
)
embedding_vector = response.data[0].embedding
print(f"Embedding dimensions: {len(embedding_vector)}")

# Multiple texts with custom dimensions
response = client.embeddings.create(
    model="text-embedding-3-large",
    input=["First text", "Second text", "Third text"],
    dimensions=256,  # Custom dimension size
    encoding_format="float",
)

for i, embedding_obj in enumerate(response.data):
    print(f"Text {i}: {len(embedding_obj.embedding)} dimensions")
    print(f"First 5 values: {embedding_obj.embedding[:5]}")
```

### Input Token Counting

Count tokens before making API requests to estimate costs and manage limits.

```python
from openai import OpenAI

client = OpenAI()

# Count tokens for a single text input
count_response = client.responses.input_tokens.count(
    model="gpt-4o",
    input="What is the capital of France?",
)
print(f"Token count: {count_response.total_tokens}")

# Count tokens with instructions
count_response = client.responses.input_tokens.count(
    model="gpt-4o",
    instructions="You are a helpful assistant.",
    input="What is the capital of France?",
)
print(f"Total tokens: {count_response.total_tokens}")

# Count tokens for multi-turn conversation
count_response = client.responses.input_tokens.count(
    model="gpt-4o",
    input=[
        {"role": "user", "content": [{"type": "input_text", "text": "Hello"}]},
        {"role": "assistant", "content": [{"type": "output_text", "text": "Hi there!"}]},
        {"role": "user", "content": [{"type": "input_text", "text": "How are you?"}]},
    ],
)
print(f"Conversation tokens: {count_response.total_tokens}")
```

### Audio - Text to Speech

Convert text to natural-sounding speech audio files.

```python
from pathlib import Path
from openai import OpenAI

client = OpenAI()

speech_file_path = Path(__file__).parent / "speech.mp3"

# Generate speech with streaming response
with client.audio.speech.with_streaming_response.create(
    model="tts-1",
    voice="alloy",  # Options: alloy, echo, fable, onyx, nova, shimmer
    input="The quick brown fox jumped over the lazy dogs",
) as response:
    response.stream_to_file(speech_file_path)

print(f"Audio saved to {speech_file_path}")

# High quality voice with different model
with client.audio.speech.with_streaming_response.create(
    model="tts-1-hd",
    voice="nova",
    input="Hello, this is a test of the text to speech system.",
) as response:
    response.stream_to_file("output.mp3")
```

### Audio - Transcription

Transcribe audio files to text using Whisper model.

```python
from pathlib import Path
from openai import OpenAI

client = OpenAI()

audio_file_path = Path("speech.mp3")

# Basic transcription
transcription = client.audio.transcriptions.create(
    model="whisper-1",
    file=audio_file_path,
)
print(transcription.text)

# Transcription with timestamp and other options
transcription = client.audio.transcriptions.create(
    model="whisper-1",
    file=open("meeting.mp3", "rb"),
    response_format="verbose_json",
    language="en",
    temperature=0.0,
)

print(f"Text: {transcription.text}")
print(f"Language: {transcription.language}")
print(f"Duration: {transcription.duration}")
```

### Audio - Translation

Translate audio from any language to English text.

```python
from pathlib import Path
from openai import OpenAI

client = OpenAI()

# Translate foreign language audio to English
translation = client.audio.translations.create(
    model="whisper-1",
    file=Path("spanish_audio.mp3"),
)
print(translation.text)

# With file handle
with open("french_audio.mp3", "rb") as audio_file:
    translation = client.audio.translations.create(
        model="whisper-1",
        file=audio_file,
        response_format="text",
    )
    print(translation)
```

### Image Generation

Generate images from text descriptions using DALL-E models.

```python
from openai import OpenAI

client = OpenAI()

# Generate single image
response = client.images.generate(
    model="dall-e-3",
    prompt="An astronaut lounging in a tropical resort in space, pixel art",
    size="1024x1024",
    quality="standard",
    n=1,
)

image_url = response.data[0].url
print(f"Image URL: {image_url}")
print(f"Revised prompt: {response.data[0].revised_prompt}")

# Generate multiple images with DALL-E 2
response = client.images.generate(
    model="dall-e-2",
    prompt="A cute baby sea otter",
    size="512x512",
    n=2,
)

for i, image in enumerate(response.data):
    print(f"Image {i+1}: {image.url}")
```

### File Management

Upload, list, retrieve, and delete files for use with various endpoints.

```python
from pathlib import Path
from openai import OpenAI

client = OpenAI()

# Upload file for fine-tuning
file = client.files.create(
    file=Path("training_data.jsonl"),
    purpose="fine-tune",
)
print(f"File ID: {file.id}")
print(f"Status: {file.status}")

# List all files
files = client.files.list()
for f in files:
    print(f"File: {f.filename} - {f.id} - {f.purpose}")

# Retrieve file info
file_info = client.files.retrieve("file-abc123")
print(f"Filename: {file_info.filename}, Size: {file_info.bytes} bytes")

# Download file content
content = client.files.content("file-abc123")
with open("downloaded.jsonl", "wb") as f:
    f.write(content.read())

# Delete file
deleted = client.files.delete("file-abc123")
print(f"Deleted: {deleted.deleted}")
```

### Fine-tuning

Create and manage fine-tuning jobs to customize models on your data.

```python
from openai import OpenAI

client = OpenAI()

# Create fine-tuning job
job = client.fine_tuning.jobs.create(
    model="gpt-4o-mini",
    training_file="file-abc123",
    hyperparameters={
        "n_epochs": 3,
        "batch_size": 4,
        "learning_rate_multiplier": 0.1,
    },
    suffix="custom-model",
)
print(f"Job ID: {job.id}")
print(f"Status: {job.status}")

# List all fine-tuning jobs
jobs = client.fine_tuning.jobs.list(limit=10)
for job in jobs:
    print(f"{job.id}: {job.status}")

# Retrieve job status
job = client.fine_tuning.jobs.retrieve("ftjob-abc123")
print(f"Model: {job.fine_tuned_model}")
print(f"Status: {job.status}")

# List job events
events = client.fine_tuning.jobs.list_events("ftjob-abc123", limit=20)
for event in events:
    print(f"{event.created_at}: {event.message}")

# Cancel job
cancelled_job = client.fine_tuning.jobs.cancel("ftjob-abc123")
```

### Conversations API

Manage conversations and conversation items for multi-turn interactions.

```python
from openai import OpenAI

client = OpenAI()

# Create a conversation
conversation = client.conversations.create(
    metadata={"user_id": "user123", "session": "abc"}
)
print(f"Conversation ID: {conversation.id}")

# Add items to conversation
item = client.conversations.items.create(
    conversation_id=conversation.id,
    type="message",
    role="user",
    content=[{"type": "text", "text": "Hello, how are you?"}],
)
print(f"Item ID: {item.id}")

# List conversation items
items = client.conversations.items.list(conversation_id=conversation.id)
for item in items:
    print(f"Item: {item.id} - {item.role}")

# Retrieve conversation
retrieved = client.conversations.retrieve(conversation.id)
print(f"Conversation metadata: {retrieved.metadata}")
```

### Beta Chatkit API

Use the beta Chatkit API for managing chat sessions and threads.

```python
from openai import OpenAI

client = OpenAI()

# Create a chat session
session = client.beta.chatkit.sessions.create(
    metadata={"user_id": "user123"}
)
print(f"Session ID: {session.id}")

# Create a thread within the session
thread = client.beta.chatkit.threads.create(
    session_id=session.id,
    metadata={"topic": "technical_support"}
)
print(f"Thread ID: {thread.id}")

# List threads in a session
threads = client.beta.chatkit.threads.list(session_id=session.id)
for thread in threads:
    print(f"Thread: {thread.id}")

# Retrieve session info
retrieved_session = client.beta.chatkit.sessions.retrieve(session.id)
print(f"Session created: {retrieved_session.created_at}")
```

### Evals API

Run evaluations on your models to measure performance.

```python
from openai import OpenAI

client = OpenAI()

# Create an eval run
eval_run = client.evals.create(
    eval_id="eval-abc123",
    data=[
        {"input": "What is 2+2?", "expected": "4"},
        {"input": "What is the capital of France?", "expected": "Paris"},
    ],
    model="gpt-4o",
)
print(f"Eval run ID: {eval_run.id}")
print(f"Status: {eval_run.status}")

# List eval runs
runs = client.evals.runs.list(limit=10)
for run in runs:
    print(f"Run {run.id}: {run.status}")

# Retrieve eval results
results = client.evals.runs.retrieve(eval_run.id)
print(f"Score: {results.score}")
print(f"Total tests: {results.total}")
```

### Containers API

Manage containers for isolated execution environments.

```python
from openai import OpenAI

client = OpenAI()

# Create a container
container = client.containers.create(
    image="python:3.11",
    command="python script.py",
    metadata={"purpose": "data_processing"}
)
print(f"Container ID: {container.id}")
print(f"Status: {container.status}")

# List containers
containers = client.containers.list()
for c in containers:
    print(f"Container: {c.id} - {c.status}")

# Upload files to container
file_upload = client.containers.files.upload(
    container_id=container.id,
    file=Path("script.py"),
    destination="/app/script.py"
)
print(f"File uploaded: {file_upload.path}")

# Retrieve container info
info = client.containers.retrieve(container.id)
print(f"Container created: {info.created_at}")
```

### Realtime API - WebSocket

Connect to the Realtime API for low-latency conversational experiences.

```python
import asyncio
from openai import AsyncOpenAI

async def main():
    client = AsyncOpenAI()

    # Connect to Realtime API
    async with client.realtime.connect(model="gpt-realtime") as connection:
        # Configure session for text modality
        await connection.session.update(
            session={
                "output_modalities": ["text"],
                "model": "gpt-realtime",
                "type": "realtime",
            }
        )

        # Send user message
        await connection.conversation.item.create(
            item={
                "type": "message",
                "role": "user",
                "content": [{"type": "input_text", "text": "Hello! Tell me a joke."}],
            }
        )

        # Create response
        await connection.response.create()

        # Process events
        async for event in connection:
            if event.type == "response.output_text.delta":
                print(event.delta, flush=True, end="")
            elif event.type == "response.output_text.done":
                print()
            elif event.type == "response.done":
                break
            elif event.type == "error":
                print(f"Error: {event.error.message}")

asyncio.run(main())
```

### Batch Processing

Create and manage batch requests for asynchronous processing of many requests.

```python
from openai import OpenAI

client = OpenAI()

# Create batch from JSONL file
batch = client.batches.create(
    input_file_id="file-abc123",
    endpoint="/v1/chat/completions",
    completion_window="24h",
    metadata={"description": "Daily processing job"},
)
print(f"Batch ID: {batch.id}")
print(f"Status: {batch.status}")

# Retrieve batch status
batch = client.batches.retrieve("batch-abc123")
print(f"Total requests: {batch.request_counts.total}")
print(f"Completed: {batch.request_counts.completed}")
print(f"Failed: {batch.request_counts.failed}")

# List all batches
batches = client.batches.list(limit=10)
for b in batches:
    print(f"{b.id}: {b.status}")

# Cancel batch
cancelled = client.batches.cancel("batch-abc123")
print(f"Cancelled: {cancelled.status}")
```

### Pagination

Handle paginated responses with automatic iteration.

```python
from openai import OpenAI

client = OpenAI()

# Auto-pagination - fetches all pages automatically
all_jobs = []
for job in client.fine_tuning.jobs.list(limit=20):
    all_jobs.append(job)
    print(f"{job.id}: {job.status}")

# Manual pagination control
first_page = client.fine_tuning.jobs.list(limit=20)
print(f"First page has {len(first_page.data)} items")

if first_page.has_next_page():
    print(f"Next page info: {first_page.next_page_info()}")
    next_page = first_page.get_next_page()
    print(f"Second page has {len(next_page.data)} items")

# Direct access to page data
for job in first_page.data:
    print(f"{job.id}")
print(f"Next cursor: {first_page.after}")
```

### Error Handling

Handle various API errors with specific exception types.

```python
import openai
from openai import OpenAI

client = OpenAI()

try:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "Hello"}],
    )
except openai.APIConnectionError as e:
    print("Server connection failed")
    print(e.__cause__)
except openai.RateLimitError as e:
    print("Rate limit exceeded - back off")
    print(f"Request ID: {e.request_id}")
except openai.AuthenticationError as e:
    print("Invalid API key")
    print(e.status_code)
except openai.BadRequestError as e:
    print("Bad request - check parameters")
    print(e.response)
except openai.APIStatusError as e:
    print(f"API error: {e.status_code}")
    print(f"Response: {e.response}")
except openai.OpenAIError as e:
    print(f"General OpenAI error: {e}")
```

### Webhook Verification

Verify and parse webhook payloads from OpenAI.

```python
from openai import OpenAI
from flask import Flask, request

app = Flask(__name__)
client = OpenAI()  # Uses OPENAI_WEBHOOK_SECRET from environment

@app.route("/webhook", methods=["POST"])
def webhook():
    request_body = request.get_data(as_text=True)

    try:
        # Verify and parse in one step
        event = client.webhooks.unwrap(request_body, request.headers)

        if event.type == "response.completed":
            print(f"Response completed: {event.data}")
        elif event.type == "response.failed":
            print(f"Response failed: {event.data}")
        else:
            print(f"Unhandled event: {event.type}")

        return "ok"
    except Exception as e:
        print(f"Invalid signature: {e}")
        return "Invalid signature", 400

# Or verify signature separately
@app.route("/webhook2", methods=["POST"])
def webhook2():
    request_body = request.get_data(as_text=True)

    try:
        client.webhooks.verify_signature(request_body, request.headers)
        event = json.loads(request_body)
        print(f"Verified event: {event}")
        return "ok"
    except Exception as e:
        return "Invalid signature", 400
```

### Raw Response Access

Access raw HTTP response data including headers and status codes.

```python
from openai import OpenAI

client = OpenAI()

# Get raw response with headers
response = client.chat.completions.with_raw_response.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello"}],
)

print(f"Status: {response.status_code}")
print(f"Headers: {response.headers}")
print(f"Request ID: {response.headers.get('x-request-id')}")

# Parse the actual response object
completion = response.parse()
print(completion.choices[0].message.content)

# Streaming response with raw access
with client.chat.completions.with_streaming_response.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Hello"}],
) as response:
    print(f"Headers: {response.headers}")
    for line in response.iter_lines():
        print(line)
```

### Custom HTTP Client Configuration

Configure HTTP client with proxies, custom transports, and timeouts.

```python
import httpx
from openai import OpenAI, DefaultHttpxClient

# Client with proxy and custom transport
client = OpenAI(
    api_key="sk-...",
    base_url="http://my.test.server.example.com:8083/v1",
    http_client=DefaultHttpxClient(
        proxy="http://my.proxy.example.com:8080",
        transport=httpx.HTTPTransport(local_address="0.0.0.0"),
    ),
    timeout=60.0,
    max_retries=3,
)

# Per-request configuration
response = client.with_options(
    timeout=120.0,
    max_retries=5
).chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "Long task"}],
)

# Context manager for automatic cleanup
with OpenAI() as client:
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "Hello"}],
    )
# HTTP client is now closed
```

### Retries and Timeouts

Configure automatic retry behavior and request timeouts.

```python
import httpx
from openai import OpenAI

# Configure default retries and timeout
client = OpenAI(
    max_retries=0,  # Disable retries
    timeout=20.0,   # 20 second timeout
)

# Granular timeout control
client = OpenAI(
    timeout=httpx.Timeout(
        connect=5.0,   # Connection timeout
        read=10.0,     # Read timeout
        write=5.0,     # Write timeout
        pool=60.0,     # Pool timeout
    ),
)

# Per-request timeout override
try:
    response = client.with_options(timeout=5.0).chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": "Quick question"}],
    )
except openai.APITimeoutError:
    print("Request timed out")
```

## Usage Summary

The OpenAI Python library (v2.6.1) is designed for building AI-powered applications with easy-to-use synchronous and asynchronous interfaces. Primary use cases include chatbots and conversational AI using the Chat Completions or Responses APIs with structured output parsing, semantic search and recommendations with embeddings, content generation for creative writing and marketing, code generation and analysis, audio processing with speech-to-text (including diarization), text-to-speech, and translation capabilities, image generation and understanding with DALL-E and vision models, video processing, custom model training through fine-tuning with checkpoint management, and model evaluation with the Evals API. The library handles streaming responses for real-time applications and supports both standard REST endpoints and WebSocket connections for low-latency realtime interactions. The Conversations API provides structured multi-turn interaction management, while the beta Chatkit API offers advanced chat session and thread management capabilities. Containers API enables isolated execution environments for code running and data processing tasks. The new input token counting API helps estimate costs before making requests.

Integration patterns follow a consistent client-based approach where you initialize a client once and reuse it for multiple requests. The library provides automatic resource management through context managers, built-in retry logic with exponential backoff for resilient applications, comprehensive type hints for IDE autocomplete and type checking, and Pydantic models for structured data validation with the responses.parse() helper method. All APIs support both synchronous and asynchronous operations, making it suitable for web servers, background workers, data pipelines, interactive applications, and embedded AI features. Error handling is granular with specific exception types for different failure scenarios, and the library includes utilities for file handling, webhook verification, pagination, and streaming response processing. The library supports Python 3.8 through 3.14 and includes recent features such as comparison filters (in/not in) for advanced querying, realtime calls support for voice and audio interactions, MCP tool integration with approval request workflows for enhanced capabilities, and improved aiohttp support (v0.1.9+) for better async concurrency performance.
