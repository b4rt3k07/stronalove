import streamlit as st
from datetime import datetime
import urllib.parse

# Ustawienia strony
st.set_page_config(page_title="Rocznicowy City Break", page_icon="💖", layout="centered")

# CSS dla jasno-różowego gradientu i animowanych serduszek w tle
background_css = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #ffe3ec 0%, #ffb3c6 100%);
    overflow: hidden;
    position: relative;
}

/* Generowanie pływających serduszek w tle */
.hearts {
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    overflow: hidden;
    z-index: 0;
    pointer-events: none;
}

.heart {
    position: absolute;
    display: block;
    list-style: none;
    width: 20px;
    height: 20px;
    background: rgba(255, 255, 255, 0.6);
    animation: animate 20s linear infinite;
    bottom: -150px;
    clip-path: path('M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z');
}

.heart:nth-child(1) { left: 25%; width: 40px; height: 40px; animation-delay: 0s; background: rgba(255, 75, 110, 0.3); }
.heart:nth-child(2) { left: 10%; width: 20px; height: 20px; animation-delay: 2s; animation-duration: 12s; background: rgba(255, 75, 110, 0.2); }
.heart:nth-child(3) { left: 70%; width: 20px; height: 20px; animation-delay: 4s; background: rgba(255, 75, 110, 0.4); }
.heart:nth-child(4) { left: 40%; width: 60px; height: 60px; animation-delay: 0s; animation-duration: 18s; background: rgba(255, 75, 110, 0.15); }
.heart:nth-child(5) { left: 65%; width: 20px; height: 20px; animation-delay: 0s; background: rgba(255, 75, 110, 0.3); }
.heart:nth-child(6) { left: 75%; width: 50px; height: 50px; animation-delay: 3s; background: rgba(255, 75, 110, 0.25); }
.heart:nth-child(7) { left: 35%; width: 70px; height: 70px; animation-delay: 7s; background: rgba(255, 75, 110, 0.1); }
.heart:nth-child(8) { left: 50%; width: 25px; height: 25px; animation-delay: 15s; animation-duration: 45s; background: rgba(255, 75, 110, 0.3); }
.heart:nth-child(9) { left: 20%; width: 15px; height: 15px; animation-delay: 2s; animation-duration: 35s; background: rgba(255, 75, 110, 0.4); }
.heart:nth-child(10) { left: 85%; width: 65px; height: 65px; animation-delay: 0s; animation-duration: 11s; background: rgba(255, 75, 110, 0.2); }

@keyframes animate {
    0% {
        transform: translateY(0) rotate(0deg);
        opacity: 1;
        border-radius: 0;
    }
    100% {
        transform: translateY(-1000px) rotate(720deg);
        opacity: 0;
        border-radius: 50%;
    }
}
</style>

<div class="hearts">
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
    <div class="heart"></div>
</div>
"""
st.markdown(background_css, unsafe_allow_html=True) 

# Inicjalizacja stanu aplikacji
if 'step' not in st.session_state:
    st.session_state.step = 1
if 'yes_size' not in st.session_state:
    st.session_state.yes_size = 18
if 'no_size' not in st.session_state:
    st.session_state.no_size = 18

# KROK 1: Zaproszenie
if st.session_state.step == 1:
    st.markdown("<h1 style='text-align: center; color: #ff4b6e;'>💕 Wyjątkowa Niespodzianka 💕</h1>", unsafe_allow_html=True)
    st.markdown("""
    <h3 style='text-align: center; line-height: 1.6;'>
        Z okazji naszej rocznicy, chciałbym cię zaprosić na 
        <span style='color: #e0115f; font-size: 2.2em; font-weight: bold; display: block; margin: 15px 0;'>
            "kilku dniowy city break"
        </span>
    </h3>
    """, unsafe_allow_html=True)
    st.write("")
    
    # Wykorzystujemy niestandardowe przyciski HTML z własnym stylowaniem i przekierowaniem stanu, aby zmiana rozmiaru działała perfekcyjnie
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button(f"Chętnie 😍", key="btn_yes_custom", use_container_width=True):
            st.session_state.step = 2
            st.rerun()
            
    with col2:
        if st.button(f"Nie chcę 😢", key="btn_no_custom", use_container_width=True):
            st.session_state.yes_size += 14
            st.session_state.no_size = max(5, st.session_state.no_size - 4)
            st.rerun()

    # Dynamicznie nadpisujemy styl przycisków w zależności od st.session_state
    st.markdown(f"""
    <style>
    div[element-to-bind-key="btn_yes_custom"] button {{
        font-size: {st.session_state.yes_size}px !important;
        height: auto !important;
        padding: 15px !important;
    }}
    div[element-to-bind-key="btn_no_custom"] button {{
        font-size: {st.session_state.no_size}px !important;
        height: auto !important;
        padding: 8px !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# KROK 2: Wybór miasta
elif st.session_state.step == 2:
    st.markdown("""
    <h2 style='text-align: center;'>
        Super, to teraz wybierz miasto z listy:
    </h2>
    """, unsafe_allow_html=True)
    
    options = [f"{i+1}. Praga - Czechy" for i in range(20)]
    selected_city = st.selectbox("Dostępne kierunki:", options)
    
    st.write("")
    if st.button("Ok ➔", use_container_width=True):
        st.session_state.step = 3
        st.rerun()

# KROK 3: Wybór daty i kalkulacja
elif st.session_state.step == 3:
    st.markdown("""
    <h3 style='text-align: center; line-height: 1.6;'>
        Super, ja też chętnie zwiedzę z tobą Pragę. Teraz musisz tylko dać mi znać kiedy by ci najbardziej pasowało, a ja załatwię całą resztę: 
    </h3>
    """, unsafe_allow_html=True)
    st.write("")
    
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Dzień wyjazdu", datetime.now())
    with col2:
        end_date = st.date_input("Dzień powrotu", datetime.now())
        
    if start_date and end_date:
        delta = (end_date - start_date).days
        if delta < 0:
            st.error("Data powrotu nie może być wcześniejsza niż data wyjazdu.")
        else:
            st.info(f"Suma dni wyjazdu: **{delta}**")
            
            # Przygotowanie maila
            mail_recipient = "programowaniebk@gmail.com"
            subject = urllib.parse.quote("Termin naszej rocznicowej wycieczki do Pragi!")
            body = urllib.parse.quote(f"Hej! Wybrałam/em następujący termin na nasz wyjazd do Pragi:\n\nOd: {start_date}\nDo: {end_date}\nŁącznie dni: {delta}\n\nBuziaki!")
            mailto_link = f"mailto:{mail_recipient}?subject={subject}&body={body}"
            
            st.write("")
            # Jedyny przycisk zatwierdzający, który wysyła maila i natychmiastowo pozwala przejść dalej
            if st.button("Zatwierdź i wyślij e-mail ✉️", use_container_width=True):
                # Otwieramy link pocztowy i przechodzimy do kroku 4
                st.markdown(f'<meta http-equiv="refresh" content="0;URL=\'{mailto_link}\'">', unsafe_allow_html=True)
                st.session_state.step = 4
                st.rerun()

# KROK 4: Ekran Końcowy
elif st.session_state.step == 4:
    st.markdown("""
    <h1 style='text-align: center; color: #ff4b6e;'>❤️ Sukces! ❤️</h1>
    <h2 style='text-align: center; line-height: 1.6;'>
        <span style='color: #e0115f; font-size: 2.0em; font-weight: bold; display: block; margin: 20px 0;'>
            "Biorę się do planowania. Lov u!!! Nie mogę się doczekać!"
        </span>
    </h2>
    """, unsafe_allow_html=True)
    st.write("")
    st.balloons()
    
    if st.button("Zacznij od nowa 🔄", use_container_width=True):
        st.session_state.step = 1
        st.session_state.yes_size = 18
        st.session_state.no_size = 18
        st.rerun()

