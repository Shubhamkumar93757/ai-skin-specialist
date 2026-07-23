#step1: install and import dependencies

from anthropic.types import base64_pdf_source
import base64
import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

#step2: create client

api_key= os.environ.get('MINIMAX_API_KEY')
base_url='https://api.minimax.io/anthropic'

client = anthropic.Anthropic(api_key=api_key, base_url= base_url)

#step 3 : create message

messages =[
    {"role": "user" , 
    "content" : [
        {
            'type': 'text',
            'text': 'hello, what can you help me with'
        }
    ],
    }
]

#IMAGE MESSAGES
folder = os.path.dirname(__file__)
image_path=os.path.join(folder,"")

with open(image_path,'rb') as file:
    image_data = base64.b64encode(file.read()).decode('utf-8')
messages=[
    {
        'role':'user',
        'content':[
            {
                'role':'image',
                'source':{
                         'type':'base64',
                         'media_type':'image/jpeg',
                         'data': image_data,

            },
        
        },
        {
           'type':'text',
           'text': 'what do you see in this image',
        },

        ]
    }
]

# video message

folder = os.path.dirname(__file__)
video_path=os.path.join(folder,"")

with open(video_path,'rb') as file:
    video_data = base64.b64encode(file.read()).decode('utf-8')

messages=[
    {
        'role':'user',
        'content':[
            {
                'role':'video',
                'source':{
                         'type':'base64',
                         'media_type':'video/mp4',
                         'data': video_data,

            },
        
        },
        {
           'type':'text',
           'text': 'what do you see in this video',
        },

        ]
    }
]


#step4: send message

response = client.messages.create(
    model="MiniMax-M3",
    max_tokens=1000,
    messages=messages,
    
)
 
 
#step5: print Respone

print(response.content[0].text)


