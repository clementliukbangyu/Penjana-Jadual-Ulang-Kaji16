import streamlit as st
from schedule_generator import generate_weekly_schedule

# --------------------------
# Subjects (16 only, as you requested)
# --------------------------
subject_options = {
    1: "Bahasa Melayu",
    2: "English",
    3: "Chinese",
    4: "Science",
    5: "Mathematics",
    6: "Sejarah",
    7: "Geografi",
    8: "Account",
    9: "Pendidikan Seni Visual",
    10: "Sains Komputer",
    11: "Pendidikan Moral",
    12: "Pendidikan Islam",
    13: "Additional Mathematics",
    14: "Physics",
    15: "Biologi",
    16: "Chemistry",
}

# --------------------------
# Categories (for user clarity only)
# --------------------------
categories = ["Tingkatan 1-3", "Sastera", "Sains"]

# --------------------------
# Streamlit Page Config
# --------------------------
st.set_page_config(page_title="📚 Penjana Jadual Ulang Kaji", layout="centered")

# Animated background (like password-checker site)
page_bg = """
<style>
@keyframes gradientMove {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
.stApp {
  background: linear-gradient(-45deg, #0f0c29, #302b63, #24243e, #3a6186);
  background-size: 400% 400%;
  animation: gradientMove 15s ease infinite;
  color: white;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# --------------------------
# Title
# --------------------------
st.title("📚 Penjana Jadual Ulang Kaji")

# --------------------------
# Step 1: Category Selection
# --------------------------
selected_category = st.selectbox("Pilih Kategori Murid", categories)

# --------------------------
# Step 2: Subject Selection
# --------------------------
st.subheader("Pilih Subjek")
selected_subjects = st.multiselect(
    "Anda boleh pilih lebih daripada satu subjek:",
    list(subject_options.values()),
)

# Select All / Clear All
col1, col2 = st.columns(2)
with col1:
    if st.button("Pilih Semua"):
        selected_subjects = list(subject_options.values())
with col2:
    if st.button("Kosongkan Pilihan"):
        selected_subjects = []

# --------------------------
# Step 3: Difficulty per subject
# --------------------------
st.subheader("Tahap Kesukaran Subjek (1 = mudah, 5 = susah)")
difficulties = {}
if selected_subjects:
    for subj in selected_subjects:
        difficulties[subj] = st.slider(
            f"{subj}", min_value=1, max_value=5, value=3
        )

# --------------------------
# Step 4: Time settings
# --------------------------
st.subheader("Tetapan Masa Belajar")
daily_hours = st.number_input("Jam Belajar Sehari", min_value=1, max_value=24, value=4)
subjects_per_day = st.number_input("Bilangan Subjek Sehari", min_value=1, max_value=10, value=3)

# --------------------------
# Step 5: Generate Button
# --------------------------
if st.button("🚀 Jana Jadual"):
    if not selected_subjects:
        st.error("Sila pilih sekurang-kurangnya satu subjek.")
    else:
        schedule = generate_weekly_schedule(
            selected_subjects, difficulties, daily_hours, subjects_per_day
        )

        st.success(f"✅ Jadual Ulang Kaji untuk kategori {selected_category} telah dijana!")
        for day, info in schedule.items():
            st.markdown(f"### {day}")
            for subj, v in info.items():
                st.write(f"- **{subj}**: {v['minutes']} min ({v['hours']} jam)")
