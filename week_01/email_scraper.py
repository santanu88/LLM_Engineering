from openai import OpenAI

# openAiSdk for setting up ollama
client = OpenAI(
    base_url="http://localhost:11434/v1",#the base url used for ollama
    api_key="ollama",  # Required by SDK, ignored by local Ollama
)

MODEL = "phi3" 



def call_llm(prompt: str) -> str:

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content


# 3. Email summarizer
def summarize_email(email: str) -> str: #input data from the user 

    

    prompt = f"""
    You are an AI email assistant.

    Analyze the following email and provide:

    1. Short summary
    2. Main points
    3. Important dates or deadlines
    4. Action items
    5. Suggested reply

    Email:
    {email}
    """

    return call_llm(prompt)

#email for testing
sample_email = """
**Subject: Project Development Update, Pending Deliverables, and Upcoming Client Review**

Hi Shantanu,

I hope you are doing well.

I wanted to share an update regarding our ongoing web application development project and discuss a few important items that need your attention before our upcoming client review.

As discussed in our previous meeting, the client expects us to complete the major development tasks by December 12, 2026. We have made good progress on the frontend implementation, but a few backend integrations and testing activities are still pending.

Here is the current project status:

**1. Frontend Development**

The main dashboard UI has been completed, including the navigation system, responsive layouts, user profile section, and dashboard analytics components. However, the notification panel still needs some improvements, particularly around real-time updates and unread notification indicators.

**2. Backend API Integration**

The authentication APIs have been integrated successfully. However, the following items are still pending:

- Complete the password reset functionality.
- Integrate the user activity tracking API.
- Implement proper API error handling and response validation.
- Verify refresh token functionality and session expiration.
- Add pagination and filtering to the user management endpoints.

Please ensure that all APIs follow the agreed response structure and include appropriate validation and error messages.

**3. Database and Performance**

During our recent testing, we noticed that some dashboard queries are taking longer than expected when retrieving large datasets. Please review the database queries and identify opportunities for optimization.

We also need to verify that database indexes are properly configured and that unnecessary API calls are minimized.

**4. Testing and Bug Fixes**

The QA team has identified several issues that need to be resolved before the next release:

- The dashboard occasionally displays outdated information after navigation.
- Some forms do not display validation messages correctly.
- The application logout functionality does not always clear the user's session.
- Mobile navigation needs additional testing on smaller screens.
- API error responses are not handled consistently across all pages.

Please coordinate with the QA team and update the issue status in ClickUp once these bugs are resolved.

**5. Upcoming Meetings and Deadlines**

We have scheduled a client review meeting for December 10, 2026, at 11:00 AM IST. Before this meeting, I need you to share the following:

- Updated project progress report by December 8, 2026.
- A list of completed and pending development tasks.
- Screenshots or a short demonstration video of the latest dashboard.
- A summary of unresolved technical issues and their expected resolution dates.

The final development handover is expected by December 12, 2026. Please make sure that the code is pushed to the production-ready branch, environment variables are documented, and deployment instructions are updated.

**6. Team Coordination**

I would also like you to coordinate with the frontend and backend developers to ensure that everyone is working according to the updated timeline. If you encounter any blockers, technical dependencies, or delays, please inform me as early as possible rather than waiting until the deadline.

Please review all the above points and share your updated execution plan by tomorrow, December 4, 2026, before 5:00 PM IST.

Let me know if you need any additional resources or support to complete these tasks.

Thanks for your cooperation and continued efforts.

Best regards,

Rahul Sharma  
Project Manager  
Technology & Product Development Team
"""



if __name__ == "__main__":
    print("\n--- Testing Ollama API ---")

    result = summarize_email(sample_email)

    print("\n--- EMAIL SUMMARY ---")
    print(result)
