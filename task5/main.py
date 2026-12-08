import math
import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    sys.exit("Missing GEMINI_API_KEY in .env")

client = genai.Client(api_key=api_key)

faqs = [
    "How do I reset my CloudSwift password? Go to the login page, click Forgot Password, and follow the email link.",
    "How do I set up two-factor authentication (2FA)? Open Account Settings > Security and scan the QR code with an authenticator app.",
    "Why is my VPN connection failing? Ensure you are using the latest CloudSwift VPN client and your MFA token is valid.",
    "How do I request access to the production Kubernetes cluster? Submit an access ticket with your team lead's approval.",
    "What should I do if a production server goes down? Check the status page first, then page the on-call SRE in #incidents.",
    "How do I view my monthly CloudSwift billing invoice? Navigate to Billing > Invoices in the admin console to download PDFs.",
    "Why was my credit card declined during auto-pay? Verify your card hasn't expired and international/online transactions are enabled.",
    "How can I upgrade or downgrade my CloudSwift plan? Go to Billing > Subscription and select the tier that fits your usage.",
    "Where do I find my API keys and rate limits? Visit Developer Settings > API Keys to generate keys and view current quotas.",
    "How do I add a new SSH key to my cloud VM? Paste your public key into ~/.ssh/authorized_keys or add it via the VM console.",
    "How often are database backups taken? Automated snapshots run every 6 hours and are retained for 30 days.",
    "How do I restore a deleted file from object storage? Enable versioning on your bucket and restore the previous object version.",
    "Why am I getting a 403 Forbidden error on my S3 bucket? Check your IAM role permissions and bucket policy for missing read/write rules.",
    "How do I invite a new teammate to our CloudSwift workspace? Go to Team > Members, click Invite, and assign their role.",
    "How do I offboard an employee and revoke their access? Deactivate their account in Team > Members, which immediately revokes all tokens.",
    "Where can I check real-time CPU and memory metrics for my instances? Open Monitoring > Metrics and select your instance ID.",
    "How do I configure custom domain SSL certificates? Add your domain under Networking > Domains; Let's Encrypt provisions SSL automatically.",
    "Why are my CI/CD pipeline builds timing out? Check if your build container is hitting the 2GB memory limit or waiting on external registries.",
    "How do I contact CloudSwift support for an urgent outage? Use the 24/7 emergency hotline in your enterprise portal or mark a ticket as P1.",
    "Can I export audit logs for compliance? Yes, go to Security > Audit Logs and export events as CSV or JSON.",
]


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


faq_res = client.models.embed_content(model="gemini-embedding-001", contents=faqs)
faq_embeddings = [e.values for e in faq_res.embeddings]


def search_faqs(question, top_k=3):
    q_res = client.models.embed_content(model="gemini-embedding-001", contents=question)
    q_vec = q_res.embeddings[0].values
    scored = [
        (cosine_similarity(q_vec, vec), faq)
        for faq, vec in zip(faqs, faq_embeddings)
    ]
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_k]


sample_questions = [
    "I can't get into my account because I forgot my login credentials.",
    "Our live website just crashed and nobody can reach it.",
    "Where can I download last month's payment receipt?",
    "My teammate left the company today, how do I shut off their permissions?",
    "The deployment job keeps hanging until it fails.",
]

for i, q in enumerate(sample_questions, 1):
    print(f"Question {i}: {q}")
    for rank, (score, faq) in enumerate(search_faqs(q), 1):
        print(f"  {rank}. [{score:.4f}] {faq}")
    print()
