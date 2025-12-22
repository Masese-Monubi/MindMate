import from model

obj analyst_agent {
    can classify(text: str) -> str by llm(prompt="Classify the mood in one word.")
}

obj therapist_agent {
    can suggest(mood: str) -> str by llm(prompt="Provide one short coping tip for " + mood)
}

walker journal_logger {
    has content: str

    can log_mood with user entry {
        new_entry = spawn here ++> entry(text=self.content)
        
        analyst = spawn analyst_agent()
        mood_label = analyst.classify(text=self.content)
        new_entry ++> emotion(label=mood_label)
        
        therapist = spawn therapist_agent()
        tips = therapist.suggest(mood=mood_label)
        new_entry ++> advice(tip=tips)
        
        print(f"MOOD:{mood_label}")
        print(f"ADVICE:{tips}")
    }
}