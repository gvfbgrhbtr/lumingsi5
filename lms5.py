import streamlit as st
st.set_page_config(page_title="网易小音乐",page_icon='🐂')
music=[
    {'url':"https://music.163.com/song/media/outer/url?id=5238992.mp3",
     'name':"偏爱",
     "photo":"https://p1.music.126.net/L-7tS-3YBuh558I8OYbA3g==/6667438510890774.jpg?param=130y130",
    "author":"葛大为"
     },
    {'url':"https://music.163.com/song/media/outer/url?id=1303464858.mp3",
     'name':"于是",
     "photo":"https://p2.music.126.net/PEGvmO3OqgGOkx4m9qxAJA==/109951163478499713.jpg?param=130y130",
    "author":"郑润泽"
        },
    {'url':"https://music.163.com/song/media/outer/url?id=1456890009.mp3",
     'name':"罗生门（Follow）",
     "photo":"https://p2.music.126.net/yN1ke1xYMJ718FiHaDWtYQ==/109951165076380471.jpg?param=130y130",
    "author":"梨冻紧 / Wiz_H张子豪"
        }
    
    
]


if 'ind' not in st.session_state:
    st.session_state['ind']=0
def next_song():
    st.session_state['ind']=(st.session_state['ind']+1)%len(music)

def prev_song():
    st.session_state['ind']=(st.session_state['ind']-1)%len(music)
st.title("简易音乐播放器")
a1,a2=st.columns([1,2])
with a1:
    st.image(music[st.session_state['ind']]['photo'])
with a2:
    st.write(music[st.session_state['ind']]['name'])
    st.write(music[st.session_state['ind']]['author'])
     
c1,c2=st.columns(2)
with c1:
    st.button('上一张',on_click=prev_song,use_container_width=True)
with c2:
    st.button('下一张',on_click=next_song,use_container_width=True)
st.subheader("音乐列表")

st.audio(music[st.session_state['ind']]['url'])
