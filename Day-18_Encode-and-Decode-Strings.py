
class Codec:

    def encode(self, strs):
        result = ""

        for word in strs:
            result += str(len(word)) + "#" + word

        return result

    def decode(self, s):
        result = []
        i = 0

        while i < len(s):
            j = i

            # Find the separator
            while s[j] != '#':
                j += 1

            # Get the length of the word
            length = int(s[i:j])

            # Extract the word
            word = s[j + 1:j + 1 + length]
            result.append(word)

            # Move to the next encoded word
            i = j + 1 + length

        return result


# Create object
codec = Codec()

words = ["hello", "world", "Python", ""]

encoded = codec.encode(words)
print("Encoded:", encoded)

decoded = codec.decode(encoded)
print("Decoded:", decoded)
