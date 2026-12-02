from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from pydantic import BaseModel, Field, field_validator

load_dotenv()


class MovieInfo(BaseModel):
    """Structured movie information extracted from a description."""

    movie_name: str = Field(min_length=1, description="Movie title, or 'Not specified'")
    director: str = Field(min_length=1, description="Director name, or 'Not specified'")
    release_year: str = Field(min_length=1, description="Release year, or 'Not specified'")
    cast: list[str] = Field(min_length=1, description="Main cast members, or ['Not specified']")
    genre: list[str] = Field(min_length=1, description="Movie genre(s), or ['Not specified']")
    plot: str = Field(min_length=1, description="Concise 2-3 sentence plot, or 'Not specified'")
    imdb_rating: str = Field(min_length=1, description="IMDb rating, or 'Not specified'")
    key_highlights: list[str] = Field(min_length=1, description="Key highlights, or ['Not specified']")

    @field_validator("movie_name", "director", "release_year", "plot", "imdb_rating")
    @classmethod
    def reject_blank_strings(cls, value: str) -> str:
        """Ensure string fields are not empty or whitespace-only."""
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Field must not be blank.")
        return cleaned

    @field_validator("cast", "genre", "key_highlights")
    @classmethod
    def reject_blank_list_items(cls, items: list[str]) -> list[str]:
        """Strip list items and ensure no empty entries remain."""
        cleaned = [item.strip() for item in items if item.strip()]
        if not cleaned:
            raise ValueError("List must contain at least one non-empty item.")
        return cleaned


parser = PydanticOutputParser(pydantic_object=MovieInfo)

prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a movie information extraction assistant.

    Your task is to analyze the given movie description
    and convert it into a structured JSON format.

    Follow these rules:
    - Extract only information from the provided description.
    - Do not invent missing information.
    - Use "Not specified" for unavailable string fields, or ["Not specified"] for unavailable list fields.
    - Keep the plot concise (2-3 sentences).
    - Return ONLY valid JSON matching the schema below.

    {format_instructions}
    """),
    ("human", "Movie Description:\n{movie_info}"),
]).partial(format_instructions=parser.get_format_instructions())

model = ChatGroq(model="openai/gpt-oss-20b")
chain = prompt | model | parser


def extract_movie_info(movie_info: str) -> MovieInfo:
    """Extract and validate structured movie information against MovieInfo."""
    return chain.invoke({"movie_info": movie_info})


if __name__ == "__main__":
    movie_info = input("Enter Movie Info: ")
    if not movie_info.strip():
        print("Please enter movie info.")
    else:
        print("\n==============Response================\n")
        try:
            response = extract_movie_info(movie_info)
            print(response.model_dump_json(indent=2))
        except Exception as e:
            print(f"Something went wrong: {e}")