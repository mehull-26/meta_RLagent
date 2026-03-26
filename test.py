from my_game.client import MyGameEnv
from my_game.models import MyGameAction

# .sync() gives you a synchronous wrapper — no async needed
with MyGameEnv(base_url="http://localhost:8000").sync() as client:

    result = client.reset()
    print("=== After reset() ===")
    print("echoed_message:", result.observation.echoed_message)
    print("done:", result.done)
    print("reward:", result.reward)
    print()

    result = client.step(MyGameAction(message="hi"))
    print("=== After step('hi') ===")
    print("echoed_message:", result.observation.echoed_message)
    print("message_length:", result.observation.message_length)
    print("reward:", result.reward)
    print()

    result = client.step(MyGameAction(message="hello world"))
    print("=== After step('hello world') ===")
    print("echoed_message:", result.observation.echoed_message)
    print("message_length:", result.observation.message_length)
    print("reward:", result.reward)
