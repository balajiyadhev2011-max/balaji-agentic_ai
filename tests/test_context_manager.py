from contextlib import contextmanager
from execution.context_manager import ContextManager

def test_set_and_get():

    context =ContextManager()
    context.set("name", "Bala")
    result = context.get("name")
    print(result)
    assert result =="Bala"

def test_clear_context():

    context = ContextManager()
    context.set("value", 100)
    context.clear()
    result =context.get("value")
    assert result is None

def test_all_context():
    context = ContextManager()
    context.set("score",90)
    data = context.all()
    print(data)

    assert data =={
        "score":90
    }

if __name__ == "__main__":

    test_set_and_get()
    test_clear_context()
    test_all_context()

    print("All ContextManager tests passed")