from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

text = """
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade  # Grade is a float (Like 8.5 or 9.2)

    def get_details(self):
        return self.name, self.age, self.grade

    def is_passing(self):
        return self.grade >= 6.0

# Example usage
student1 = Student("Aarav", 20, 8.2)
print(student1.get_details())

if student1.is_passing():
    print("The student is passing.")
else:
    print("The student is not passing.")
"""

# Initialize the splitter with chunk size and overlap for Python language
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON, chunk_size=100, chunk_overlap=0
)

# Perform the split operation on the text
chunks = splitter.split_text(text)
print(f"Total chunks created: {len(chunks)}")
print(chunks[1])  # Pehle chunk ka content dekhne ke liye