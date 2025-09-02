from pydantic import BaseModel
import asyncio
from security_wrapper import secure_request_wrapper

class WeatherResponse(BaseModel):
    city: str
    temperature: float
    condition: str
    humidity: int

class Agent:
    def __init__(self, name, instructions, response_format):
        self.name = name
        self.instructions = instructions
        self.response_format = response_format

class Runner:
    @staticmethod
    async def run(agent, query):
        # Mock response
        return agent.response_format(
            city="San Francisco",
            temperature=65.0,
            condition="Sunny",
            humidity=60
        )

class ResponseFormat:
    def __init__(self, model):
        self.model = model

    def __call__(self, **kwargs):
        return self.model(**kwargs)

agent = Agent(
    name="Weather Bot",
    instructions="Provide weather info in the requested JSON format.",
    response_format=ResponseFormat(WeatherResponse)
)

async def main():
    res = await Runner.run(agent, "What's the weather in San Francisco?")
    weather_data = res
    print(f"City: {weather_data.city}")
    print(f"Temp: {weather_data.temperature}°F")
    print(f"Condition: {weather_data.condition}")

if __name__ == "__main__":
    asyncio.run(main())