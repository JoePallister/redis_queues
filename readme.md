

This toy example is to demonstrate scalability of Redis. 

## How to set up

### Virtual environment

Set up a venv with 

```uv venv```

and activate it with

```source .venv/bin/activate```

Install requirements with

```uv pip install -r requirements.txt```

### Redis

Bring up the Redis container with 

```docker composer up -d```

## Demonstrating queue reader and writer scalability

Run the queue_writer.py or queue_reader.py files to set up producers and consumers. These are hardcoded to produce or consume one record per second. Multiple copies of each can demostrate having multiple workers, e.g. one producer and two consumers can be run to show that the queue will eventually become empty.

