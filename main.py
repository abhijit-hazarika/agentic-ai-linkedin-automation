
import os
import json
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Gemini configuration
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

MODEL = os.environ["GEMINI_MODEL"]

# FastAPI application
app = FastAPI(
    title="LinkedIn Content Automation",
    version="1.0.0"
)


# Input request structure
class LinkedInRequest(BaseModel):
    brand: str
    industry: str
    tone: str
    audience: str
    context: str


# Structured agent outputs
class IdeasOutput(BaseModel):
    ideas: list[str]


class DraftOutput(BaseModel):
    draft: str
    confidence: float


class HashtagsOutput(BaseModel):
    hashtags: list[str]


# Common Gemini function
def generate_response(prompt, schema):

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=schema
        )
    )

    return schema.model_validate_json(response.text)


# Agent 1: Ideation Agent
def ideation_agent(request):

    logger.info("Ideation Agent started")

    prompt = f"""
    You are a LinkedIn Content Ideation Agent.

    Brand: {request.brand}
    Industry: {request.industry}
    Audience: {request.audience}
    Context: {request.context}

    Generate exactly three relevant LinkedIn post ideas.
    Avoid unsupported factual claims.
    """

    result = generate_response(prompt, IdeasOutput)

    logger.info("Ideation Agent completed")

    return result.ideas


# Agent 2: Drafting Agent
def drafting_agent(request, ideas):

    logger.info("Drafting Agent started")

    prompt = f"""
    You are a professional LinkedIn Drafting Agent.

    Brand: {request.brand}
    Industry: {request.industry}
    Tone: {request.tone}
    Audience: {request.audience}
    Context: {request.context}

    Available ideas:
    {json.dumps(ideas)}

    Select the most suitable idea and write
    a LinkedIn post under 150 words.

    Do not include hashtags.
    Do not invent statistics or company achievements.

    Provide a confidence score between 0 and 1
    based on relevance, clarity, brand alignment
    and factual reliability.
    """

    result = generate_response(prompt, DraftOutput)

    logger.info("Drafting Agent completed")

    return result


# Agent 3: Hashtag Agent
def hashtag_agent(draft):

    logger.info("Hashtag Agent started")

    prompt = f"""
    You are a LinkedIn Hashtag Agent.

    Generate exactly five relevant hashtags
    for the following LinkedIn post:

    {draft}

    Each hashtag must begin with #.
    """

    result = generate_response(prompt, HashtagsOutput)

    logger.info("Hashtag Agent completed")

    return result.hashtags


# Health check endpoint
@app.get("/")
def health_check():

    return {
        "status": "running",
        "service": "LinkedIn Content Automation"
    }


# Main LinkedIn endpoint
@app.post("/linkedin")
def generate_linkedin_post(request: LinkedInRequest):

    try:

        logger.info("LinkedIn workflow started")

        ideas = ideation_agent(request)

        draft_result = drafting_agent(request, ideas)

        hashtags = hashtag_agent(draft_result.draft)

        confidence = max(
            0.0,
            min(1.0, draft_result.confidence)
        )

        result = {
            "brand": request.brand,
            "ideas": ideas,
            "draft": draft_result.draft,
            "confidence": confidence,
            "hashtags": hashtags
        }

        logger.info(
            "Workflow completed. Confidence: %s",
            confidence
        )

        return result

    except Exception as error:

        logger.exception("Workflow failed")

        raise HTTPException(
            status_code=502,
            detail="Content generation failed"
        )
