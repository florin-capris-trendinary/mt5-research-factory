"""Excerpt, shortened: the language model proposes, the schema decides.

The local model (Ollama) only fills in parameters of a strategy description.
It never writes results. An answer that breaks the schema is rejected and
requested again, together with the exact validation error.
"""


class StrategyGenerator:

    def generate(self, theme, strategy_id):
        errors = []
        prompt = build_prompt(theme, strategy_id)

        for attempt in range(1, self.max_retries + 1):
            res = self.client.generate_json(prompt=prompt, system=SYSTEM_PROMPT)
            if not res.success:
                errors.append(f"attempt {attempt}: {res.error_message}")
                continue
            try:
                spec = parse_spec(res.parsed)          # Pydantic: types, ranges, dependencies
                return spec, errors
            except ValidationError as ex:
                summary = summarize_validation_errors(ex)
                errors.append(f"attempt {attempt}: validation: {summary}")
                prompt = build_retry_prompt(theme, strategy_id, summary)

        return None, errors                            # the caller falls back to parameter sweeps
