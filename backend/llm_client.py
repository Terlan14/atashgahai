import re
from openai import OpenAI

# Qwen3.5 "reasoning" modelidir — cavabdan əvvəl daxili düşünmə prosesini
# <think>...</think> bloku daxilində göstərir. Server tərəfdə --reasoning-parser
# qwen3 bayrağı bunu adətən ayırıb ayrıca "reasoning_content" sahəsinə qoyur,
# amma hər ehtimala qarşı, əgər bir səbəbdən bu bloklar əsas cavabın içində
# qalarsa, onları burada təmizləyirik ki, istifadəçiyə çatan cavab səliqəli olsun.
_THINK_BLOCK_PATTERN = re.compile(r"<think>.*?</think>", re.DOTALL)


class LLMClient:
    def __init__(self, base_url: str, model_name: str):
        # api_key mütləq bir dəyər tələb edir, amma vLLM onu yoxlamır —
        # buna görə "not-needed" kimi boş bir dəyər kifayətdir
        self.client = OpenAI(base_url=f"{base_url}/v1", api_key="not-needed")
        self.model_name = model_name

    def generate_answer(self, question: str, context: str) -> str:
        system_prompt = (
            "Sən yalnız aşağıda verilən konteksə əsaslanaraq suallara cavab verən "
            "köməkçisən. Əgər cavab kontekstdə yoxdursa, bunu açıq şəkildə bildir, "
            "uydurma məlumat vermə.\n\n"
            f"Kontekst:\n{context}"
        )
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
            temperature=0.2,
        )
        answer = response.choices[0].message.content
        # Ehtiyat təmizləmə: cavabın içində qalan thinking blokunu çıxarırıq
        cleaned = _THINK_BLOCK_PATTERN.sub("", answer).strip()
        return cleaned if cleaned else answer
