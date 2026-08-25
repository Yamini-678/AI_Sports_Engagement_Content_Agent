from google import genai

from Backend.config import settings

from Backend.schemas import (
    MCQ,
    TrueFalse,
    Poll,
    FillBlank,
    GuessNumber,
)


class GeminiService:

    def __init__(self):

        self.client = genai.Client(
            api_key=settings.gemini_api_key
        )

        self.model = settings.gemini_model


    def _generate(
        self,
        prompt: str,
        response_schema,
    ):

        response = self.client.models.generate_content(

            model=self.model,

            contents=prompt,

            config={
                "response_mime_type": "application/json",
                "response_schema": response_schema,
            },
        )

        return response_schema.model_validate_json(
            response.text
        )


    def generate_mcq(
        self,
        sport: str,
        topic: str,
        context: str,
    ):

        prompt = f"""
You are a sports engagement content generator.

Create ONE multiple-choice question.

Sport:
{sport}

Topic:
{topic}

Use ONLY the supplied evidence.

Evidence:
{context}

Requirements:
- Exactly 4 options.
- Exactly one correct answer.
- Do not invent facts.
- Keep the question suitable for Instagram engagement.
- Provide a short explanation.
"""

        return self._generate(
            prompt,
            MCQ,
        )


    def generate_true_false(
        self,
        sport: str,
        topic: str,
        context: str,
    ):

        prompt = f"""
You are a sports engagement content generator.

Create ONE True/False question.

Sport:
{sport}

Topic:
{topic}

Evidence:
{context}

Requirements:
- The statement must be factually supported.
- Answer must be exactly True or False.
- Provide a short explanation.
- Do not invent information.
"""

        return self._generate(
            prompt,
            TrueFalse,
        )


    def generate_poll(
        self,
        sport: str,
        topic: str,
        context: str,
    ):

        prompt = f"""
You are a sports social media engagement generator.

Create ONE opinion-based sports poll.

Sport:
{sport}

Topic:
{topic}

Evidence:
{context}

Requirements:
- The poll should encourage discussion.
- Provide 2 to 5 options.
- Do not present an unsupported factual claim as fact.
"""

        return self._generate(
            prompt,
            Poll,
        )


    def generate_fill_blank(
        self,
        sport: str,
        topic: str,
        context: str,
    ):

        prompt = f"""
Create ONE sports fill-in-the-blank question.

Sport:
{sport}

Topic:
{topic}

Evidence:
{context}

Requirements:
- The answer must be directly supported by the evidence.
- Keep it concise.
- Provide an explanation.
- Do not invent facts.
"""

        return self._generate(
            prompt,
            FillBlank,
        )


    def generate_guess_number(
        self,
        sport: str,
        topic: str,
        context: str,
    ):

        prompt = f"""
Create ONE Guess the Number sports question.

Sport:
{sport}

Topic:
{topic}

Evidence:
{context}

Requirements:
- The answer must be a number.
- The number must be directly supported by the evidence.
- Provide a useful hint.
- Do not invent the answer.
"""

        return self._generate(
            prompt,
            GuessNumber,
        )        


        
            

