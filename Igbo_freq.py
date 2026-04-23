from collections import Counter
import re

text = """
Obi gara ahịa. O zụrụ ji, ede na akwukwo nri.
Ada gara ụlọ akwụkwọ. Ọ gụrụ akwụkwọ Igbo.
Obi hụrụ Ada.
"""

# simple clean: remove punctuation, keep Unicode letters
words = re.findall(r"\w+", text.lower(), flags=re.UNICODE)
freq = Counter(words)

print("Word Frequencies in Igbo:")
for word, count in freq.most_common():
    print(f"{word} : {count}")