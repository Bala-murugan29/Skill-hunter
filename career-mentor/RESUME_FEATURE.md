# Resume Upload & Skill Extraction Feature

## Overview
This feature allows users to upload their resume (PDF, DOCX, or TXT format) and automatically extract skills and experience information into their profile.

## Files Modified

### 1. [agent/tools.py](agent/tools.py#L356)
**Added:** `ResumeParser` class with the following methods:
- `extract_text_from_pdf()` - Extracts text from PDF files using PyPDF2
- `extract_text_from_docx()` - Extracts text from DOCX files using python-docx
- `parse_resume()` - Uses AI to parse resume text and extract structured information
- `_fallback_parse()` - Fallback parsing using keyword matching if AI parsing fails

**Features:**
- Extracts: name, email, phone, summary, skills, experience, education, certifications
- Categorizes skills by type: programming languages, frameworks, tools, soft skills, domain expertise
- Calculates years of experience from dates
- Provides fallback parsing for robust error handling

### 2. [agent/__init__.py](agent/__init__.py)
**Updated:** Added `ResumeParser` to module exports

### 3. [app.py](app.py)
**Updated:**
- Added `ResumeParser` import from agent module
- Added resume parser initialization in session state
- Enhanced `show_profile_setup()` function with:
  - Resume upload section with file uploader (PDF, DOCX, TXT support)
  - "Extract Skills from Resume" button
  - Display of extracted information:
    - Name, email, phone, experience level
    - All extracted skills displayed as badges
    - Skills organized by category (programming languages, frameworks, tools, soft skills)
  - Form pre-population with extracted resume data
  - Manual profile entry form (existing functionality preserved)

## User Workflow

1. **Navigate to Profile Setup page**
2. **Upload Resume (Optional)**
   - Click "Choose a resume file"
   - Select a PDF, DOCX, or TXT file
   - Click "📥 Extract Skills from Resume" button
3. **Review Extracted Information**
   - View automatically extracted: name, email, phone, experience level
   - Review extracted skills displayed as badges
   - See skills organized by category
4. **Confirm Profile**
   - The form is pre-populated with extracted data
   - Edit fields as needed
   - Click "Save Profile" button

## Technical Details

### Resume Parsing Flow
```
1. File Upload → 2. Extract Text → 3. AI Parse → 4. Display Results → 5. Pre-fill Form
```

### Supported File Formats
- **PDF** - Extracted using PyPDF2
- **DOCX** - Extracted using python-docx
- **TXT** - Plain text files

### AI Integration
- Uses OpenRouter API (configured via CONFIG_MODEL_NAME)
- Sends resume text to Claude model for intelligent parsing
- Returns structured JSON with:
  - Contact information
  - Skills (both detailed list and categorized)
  - Experience history with accomplishments
  - Education and certifications
  - Experience level assessment

### Fallback Mechanism
- If AI parsing fails, uses keyword matching for common skills
- Ensures graceful degradation without complete failure

## Dependencies
- `PyPDF2>=3.0.1` - PDF text extraction (already in requirements)
- `python-docx>=1.1.0` - DOCX text extraction (already in requirements)
- `streamlit>=1.30.0` - UI components (already in requirements)

## Example Usage

```python
# In the Profile Setup page:
resume_parser = ResumeParser()

# Extract from PDF
pdf_file = st.file_uploader("Choose resume", type=["pdf"])
if pdf_file:
    text = resume_parser.extract_text_from_pdf(pdf_file)
    parsed_data = resume_parser.parse_resume(text)
    
    # Results contain:
    # {
    #     "name": "John Doe",
    #     "skills": ["Python", "JavaScript", "React", ...],
    #     "experience_level": "mid",
    #     "years_of_experience": 5.0,
    #     ...
    # }
```

## Features

✅ **Multiple File Format Support** - PDF, DOCX, TXT
✅ **AI-Powered Extraction** - Intelligent skill recognition
✅ **Skill Categorization** - Organized by type
✅ **Form Pre-population** - Auto-fill with extracted data
✅ **Error Handling** - Graceful fallback and user feedback
✅ **User-Friendly UI** - Clear instructions and visual feedback
✅ **Optional Feature** - Users can still manually enter profile

## Future Enhancements
- Support for additional formats (RTF, HTML)
- Skill proficiency level extraction
- Timeline visualization of experience
- Duplicate skill detection and merging
- Resume validation and completeness scoring
