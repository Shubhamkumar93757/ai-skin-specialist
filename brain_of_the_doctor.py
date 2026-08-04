#step1: install and import dependencies

from anthropic.types import base64_pdf_source
import base64
from groq import Groq
from dotenv import load_dotenv
import os
import mimetypes

load_dotenv()


# def encode_file(filepath):
#     with open(filepath, 'rb') as file:
#         return base64.b64encode(file.read()).decode('utf-8')

def get_media_type(filepath, fallback):
    media_type,_ = mimetypes.guess_type(filepath)
    return media_type or fallback


def prepare_media_content(image_filepath= None, video_filepath=None):
    """
    Build the base64-encoded media content block(imageor video) that will be 
    attached to the prompt.

    This is split out from brain_of_the_doctor() on purpose: reading+base64
    encoding a file is pure I/O/CPU work that does NOT depend on the patient's
    transcribed text, so main.py can run this concurrently (in a worker thread) alongside the audio
    transcription call instead of waiting for the transcription to finish first.

    
    """
    # Groq does not currently support video files natively in its vision models.
    # We will only process the image if it is provided.
    if image_filepath:
        media_type = get_media_type(image_filepath, 'image/png')
        base64_data = encode_file(image_filepath)
        return {
            'type': 'image_url',
            'image_url': {
                'url': f'data:{media_type};base64,{base64_data}',
            },
        }
    return None



def brain_of_the_doctor(patient_text, image_filepath= None, video_filepath= None, media_content= None):
    """
    Args:
        patient_text: transcribed patient speech.
        image_filepath/ video_filepath: used only if media_content is not
        already  provided(kept for backwards compatibility/ standalone use).
        media_content: a pre-built content block from prepare_media_content().
        pass this in when you've already encoded the media elsewhere
        (e.g. in parallel with transcription) so we don't ecnode it twice.
    
    """

    groq_api_key = os.environ.get("GROQ_API_KEY")

    prompt = (
    "You are a confident, natural doctor specializing in skin care. Speak with the reassurance, clarity, and authority of a real doctor. "
    "Limit your entire response to two or three sentences maximum. "
    "If the patient has not provided a video and only an image, your absolute priority is to ask them to provide a video first because mention that you need more details and you need a video showing the problem. "
    "Do not use any special characters, symbols, asterisks, or markdown formatting in your response because it will be converted directly to audio.\n\n"
    f"Patient text: {patient_text}"
)

    if media_content is None:
        media_content = prepare_media_content(image_filepath, video_filepath)

    client = Groq(api_key=groq_api_key)
    
    # Build content list
    messages_content = [{"type": "text", "text": prompt}]
    if media_content:
        messages_content.append(media_content)

    response = client.chat.completions.create(
        model=os.environ.get("GROQ_VISION_MODEL", "llama-3.2-11b-vision-preview"),
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": messages_content,
            }
        ],
    )

    doctors_response_in_text = response.choices[0].message.content

    return doctors_response_in_text



   


# #step2: create client

# api_key= os.environ.get('MINIMAX_API_KEY')
# base_url='https://api.minimax.io/anthropic'

# client = anthropic.Anthropic(api_key=api_key, base_url= base_url)

# #step 3 : create message

# messages =[
#     {"role": "user" , 
#     "content" : [
#         {
#             'type': 'text',
#             'text': 'hello, what can you help me with'
#         }
#     ],
#     }
# ]

# #IMAGE MESSAGES
# folder = os.path.dirname(__file__)
# image_path=os.path.join(folder,"")

# with open(image_path,'rb') as file:
#     image_data = base64.b64encode(file.read()).decode('utf-8')
# messages=[
#     {
#         'role':'user',
#         'content':[
#             {
#                 'role':'image',
#                 'source':{
#                          'type':'base64',
#                          'media_type':'image/jpeg',
#                          'data': image_data,

#             },
        
#         },
#         {
#            'type':'text',
#            'text': 'what do you see in this image',
#         },

#         ]
#     }
# ]

# # video message

# folder = os.path.dirname(__file__)
# video_path=os.path.join(folder,"")

# with open(video_path,'rb') as file:
#     video_data = base64.b64encode(file.read()).decode('utf-8')

# messages=[
#     {
#         'role':'user',
#         'content':[
#             {
#                 'role':'video',
#                 'source':{
#                          'type':'base64',
#                          'media_type':'video/mp4',
#                          'data': video_data,

#             },
        
#         },
#         {
#            'type':'text',
#            'text': 'what do you see in this video',
#         },

#         ]
#     }
# ]


# #step4: send message

# response = client.messages.create(
#     model="MiniMax-M3",
#     max_tokens=1000,
#     messages=messages,
    
# )
 
 
# #step5: print Respone

# print(response.content[0].text)


