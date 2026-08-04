#step1: install and import dependencies

from anthropic.types import base64_pdf_source
import base64
import anthropic
from dotenv import load_dotenv
import os
import mimetypes

load_dotenv()


def encode_file(filepath):
    with open(filepath, 'rb') as file:
        return base64.b64encode(file.read()).decode('utf-8')

def get_media_type(filepath, fallback):
    media_type,_ = mimetypes.guess_type(filepath)
    return media_type or fallback

def brain_of_the_doctor(patient_text, image_filepath= None, video_filepath= None):
    minimax_api_key = os.environ.get("MINIMAX_API_KEY")

    prompt = (
    "You are a confident, natural doctor specializing in skin care. Speak with the reassurance, clarity, and authority of a real doctor. "
    "Limit your entire response to two or three sentences maximum. "
    "If the patient has not provided a video and only an image, your absolute priority is to ask them to provide a video first because mention that you need more details and you need a video showing the problem. "
    "Do not use any special characters, symbols, asterisks, or markdown formatting in your response because it will be converted directly to audio.\n\n"
    f"Patient text: {patient_text}"
)

    media_content = None

    if video_filepath:
        media_content = {
            "type": "video",
            "source": {
                "type": "base64",
                "media_type": get_media_type(video_filepath, "video/mp4"),
                "data": encode_file(video_filepath),
            },
        }
    elif image_filepath:
        media_content = {
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": get_media_type(image_filepath, "image/png"),
                "data": encode_file(image_filepath),
            },
        }

    client = anthropic.Anthropic(
        api_key=minimax_api_key,
        base_url=os.environ.get("MINIMAX_BASE_URL", "https://api.minimax.io/anthropic"),
    )
    
    # Build content list
    messages_content = []
    if media_content:
        messages_content.append(media_content)
    messages_content.append({"type": "text", "text": prompt})

    response = client.messages.create(
        model=os.environ.get("MINIMAX_MODEL", "MiniMax-M3"),
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": messages_content,
            }
        ],
    )

    doctors_response_in_text = response.content[0].text

    return doctors_response_in_text



def prepare_media_content(image_file)    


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


