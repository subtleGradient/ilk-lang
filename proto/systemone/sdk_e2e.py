"""End-to-end check with the published TypeSafe Python SDK (pip install typesafe-sdk; tested with 0.7.6), pointed at
the local server by configuration alone: TYPESAFE_BASE_URL=http://127.0.0.1:8077 TYPESAFE_API_KEY=<anything>.

    TYPESAFE_BASE_URL=http://127.0.0.1:8077 TYPESAFE_API_KEY=local <sdk-python> proto/systemone/sdk_e2e.py

Unchanged client code: the requests below are the SDK's own quick-start examples. Exits non-zero on any mismatch.
"""
from typesafe_sdk import Choice, Noul, Score, TypeSafeClient
from typesafe_sdk._core.errors import TypeSafeUnprocessableEntityError

TICKET = "I was charged twice. Please fix this ASAP."

with TypeSafeClient() as client:   # reads TYPESAFE_API_KEY, TYPESAFE_BASE_URL; model defaults to jev-latest
    models = client.models.list()
    assert models.models and models.models[0].name, models

    # each type alone
    n = client.system_one(state={"ticket": TICKET}, questions={"billing": Noul(instructions="Is this ticket about billing?")})
    assert 0 <= n.nouls["billing"].noul <= 1
    c = client.system_one(state=TICKET, questions={"tone": Choice(
        instructions="What is the customer's tone?", criteria={"calm": None, "frustrated": None, "angry": None})})
    tone = c.choices["tone"]
    assert tone.choice in ("calm", "frustrated", "angry") and 0 <= tone.confidence <= 1
    assert abs(sum(tone.probabilities.values()) - 1) < 1e-3
    s = client.system_one(state=TICKET, questions={"urgency": Score(
        instructions="How urgent is this ticket?", criteria=["can wait", "this week", "today"])})
    u = s.scores["urgency"]
    assert set(u.probabilities) == {0, 1, 2} and u.legend[2] == "today" and 0 <= u.score <= 2

    # the quick start: three types in one request, and a state above 1 KiB so the SDK zstd-compresses the body
    big = {"ticket": TICKET, "history": ["Earlier: the customer asked about invoices and was answered."] * 30}
    r = client.system_one(state=big, questions={
        "billing": Noul(instructions="Is this ticket about billing?"),
        "tone": Choice(instructions="What is the customer's tone?",
                       criteria={"calm": None, "frustrated": None, "angry": None}),
        "urgency": Score(instructions="How urgent is this ticket?", criteria=["can wait", "this week", "today"])})
    assert set(r.answers) == {"billing", "tone", "urgency"}, r.answers
    assert r.usage.input_tokens > 0 and r.usage.output_tokens == 0
    print(f"sdk: model={r.model} billing={r.nouls['billing'].noul:.3f} tone={r.choices['tone'].choice} "
          f"urgency={r.scores['urgency'].score:.2f} tokens={r.usage.input_tokens}")

    # validation failures surface as the SDK's 422 error (the SDK itself allows a one-label choice)
    for bad in ({"q": Choice(instructions="x", criteria={"only": "one"})},
                {"q": Score(instructions="x", criteria=[str(i) for i in range(11)])},
                {"q": {"type": "predict", "instructions": "x"}}):
        try:
            client.system_one(state=TICKET, questions=bad)
        except TypeSafeUnprocessableEntityError as e:
            assert e.status == 422
        else:
            raise AssertionError(f"expected 422 for {bad}")
    print("sdk: ok")
