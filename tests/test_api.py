from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
from app.main import app

client = TestClient(app)

def test_summarize_success():
    with patch("app.api.routes.llm") as mock_llm:
        mock_llm.summarize.return_value = "Resumen del texto."
        
        response = client.post(
            "/summarize",
            content="Este es un texto largo que necesita ser resumido.",
            headers={"Content-Type": "text/plain"}
        )
        
        assert response.status_code == 200
        assert response.json() == {"summary": "Resumen del texto."}


def test_summarize_empty_body():
    response = client.post(
        "/summarize",
        content="",
        headers={"Content-Type": "text/plain"}
    )
    
    assert response.status_code == 200


def test_summarize_multiline_text():
    with patch("app.api.routes.llm") as mock_llm:
        mock_llm.summarize.return_value = "Resumen de múltiples párrafos."
        
        text = "Párrafo uno con bastante contenido.\n\nPárrafo dos con más contenido."
        response = client.post(
            "/summarize",
            content=text,
            headers={"Content-Type": "text/plain"}
        )
        
        assert response.status_code == 200
        assert "summary" in response.json()


def test_summarize_markdown_links():
    with patch("app.api.routes.llm") as mock_llm:
        mock_llm.summarize.return_value = "Resumen sin links."
        
        text = "Katharine [Hartford](https://es.wikipedia.org/wiki/Hartford) fue una actriz."
        response = client.post(
            "/summarize",
            content=text,
            headers={"Content-Type": "text/plain"}
        )
        
        assert response.status_code == 200
        mock_llm.summarize.assert_called_once()
        # Verifica que el texto llegó limpio al LLM
        call_arg = mock_llm.summarize.call_args[0][0]
        assert "](https://" not in call_arg


def test_summarize_llm_error():
    with patch("app.api.routes.llm") as mock_llm:
        mock_llm.summarize.side_effect = RuntimeError("LLM timeout")
        
        response = client.post(
            "/summarize",
            content="Texto cualquiera.",
            headers={"Content-Type": "text/plain"}
        )
        
        assert response.status_code == 500