import os
import base64
import json

from flask import Flask, jsonify, render_template, request
from openai import OpenAI

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 12 * 1024 * 1024


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return jsonify({"error": "OpenAI API 키가 서버에 등록되지 않았습니다."}), 503

    images = request.files.getlist("images")
    if not images:
        return jsonify({"error": "촬영한 사진이 없습니다."}), 400

    content = [{
        "type": "input_text",
        "text": (
            "여러 장의 사진은 같은 안경 렌즈를 카메라로 촬영한 연속 장면입니다. "
            "화면에서 관찰할 수 있는 광학적 특징을 종합해 볼록렌즈인지 오목렌즈인지 판단하세요. "
            "명확한 근거가 없으면 uncertain으로 답하세요. "
            "사진만으로 실제 디옵터 수치를 측정하거나 추론할 수 없으므로 숫자 도수는 만들지 마세요. "
            "관찰한 특징을 짧은 한국어 문장으로 설명하세요."
        )
    }]

    for image in images[:6]:
        raw = image.read()
        if not raw:
            continue
        mime = image.mimetype or "image/jpeg"
        if mime not in ("image/jpeg", "image/png", "image/webp"):
            continue
        encoded = base64.b64encode(raw).decode("utf-8")
        content.append({
            "type": "input_image",
            "image_url": f"data:{mime};base64,{encoded}",
            "detail": "auto"
        })

    if len(content) == 1:
        return jsonify({"error": "분석할 수 있는 사진 형식이 없습니다."}), 400

    try:
        client = OpenAI(api_key=api_key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-6.3-astra"),
            input=[{"role": "user", "content": content}],
            text={
                "format": {
                    "type": "json_schema",
                    "name": "lens_classification",
                    "strict": True,
                    "schema": {
                        "type": "object",
                        "properties": {
                            "lens_type": {
                                "type": "string",
                                "enum": ["convex", "concave", "uncertain"]
                            },
                            "confidence": {
                                "type": "string",
                                "enum": ["low", "medium", "high"]
                            },
                            "observations": {"type": "string"}
                        },
                        "required": ["lens_type", "confidence", "observations"],
                        "additionalProperties": False
                    }
                }
            }
        )
        return jsonify(json.loads(response.output_text))
    except Exception:
        app.logger.exception("AI image analysis failed")
        return jsonify({"error": "AI 분석에 실패했습니다. API 키와 사용 가능 여부를 확인해 주세요."}), 502


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=False)
