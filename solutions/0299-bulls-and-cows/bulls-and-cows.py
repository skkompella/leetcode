class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        from collections import Counter
        guess_counts = Counter(guess)
        secret_counts = Counter(secret)

        cows = 0
        for key in guess_counts.keys():
            cows += min(secret_counts[key], guess_counts[key])
        
        bulls = 0
        for i in range(len(guess)):
            if guess[i] == secret[i]:
                bulls += 1
                cows -= 1
        
        return str(bulls) + 'A' + str(cows) + 'B'
