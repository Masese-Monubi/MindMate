import from model
import from agents

walker init {
    can start_node with user entry {
        try {
            f = open("input.txt", "r")
            user_text = f.read()
            f.close()
        } else {
            user_text = "I am feeling neutral"
        }
        
        # Mandatory Requirement: Spawning the Logger Agent
        spawn here ++> journal_logger(content=user_text)
    }
}