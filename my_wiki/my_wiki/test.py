from xml.etree import ElementTree as ET

# Load and parse the XML file
file_path = 'filename.xml'
tree = ET.parse(file_path)
root = tree.getroot()

# Namespace to parse the XML properly
namespace = '{http://www.mediawiki.org/xml/export-0.11/}'

# Extract page titles and their content
pages = []
for page in root.findall(f'{namespace}page'):
    title = page.find(f'{namespace}title').text
    revision = page.find(f'{namespace}revision')
    content = revision.find(f'{namespace}text').text
    pages.append({'title': title, 'content': content})

# Show how many pages were found to give an idea of the next steps
print (len(pages))


import os
import mwparserfromhell

# Define a function to convert MediaWiki markup to Markdown
def mediawiki_to_markdown(mediawiki_text):
    # Parse the MediaWiki text
    wikicode = mwparserfromhell.parse(mediawiki_text)
    # Basic conversion to Markdown (this can be expanded with more complex rules as needed)
    markdown_text = str(wikicode).replace("'''", "**").replace("''", "*")
    return markdown_text

# Directory to save the Markdown files
output_dir = './'
os.makedirs(output_dir, exist_ok=True)

# Convert and save each page
for page in pages:
    markdown_content = mediawiki_to_markdown(page['content'])
    # Create a valid filename from the title
    filename = f"{page['title'].replace('/', '-').replace(' ', '_')}.md"
    file_path = os.path.join(output_dir, filename)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)

# Return the path to the directory containing the Markdown files
output_dir
