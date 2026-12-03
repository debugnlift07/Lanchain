from langchain_community.document_loaders import TextLoader

loaders = TextLoader(
    file_path="documents/company_policy.txt",  # Replace with your file path
    encoding="utf-8",  # Specify the encoding of your text file
)

documents = loaders.load()

for doc in documents:
    print("Content:",doc.page_content)  # Print the content of each document
    print("Metadata:",doc.metadata)  # Print the metadata of each document