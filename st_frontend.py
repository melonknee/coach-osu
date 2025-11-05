import streamlit as st
from profiles import create_profile, get_notes, get_profile
from form_submit import update_personal_info, add_note, delete_note

st.title("Coach OSU! Your own personal fitness coach")

@st.fragment()
def personal_data_form():
    with st.form("personal_data"):
        st.header("Personal Data")

        profile = st.session_state.profile
        
        # Safety check - ensure profile has general section
        general = profile.get("general", {}) if profile else {}

        name = st.text_input("Name", value=general.get("name", "")) # general.get("name", "") is similar to profile["general"]["name"]) but it returns "" when no name exists
        age = st.number_input(
            "Age", min_value=1, max_value=120, step=1, value=general.get("age", 25)
        )
        weight = st.number_input(
            "Weight (kg)",
            min_value=0.0,
            max_value=300.0,
            step=0.1,
            value=float(general.get("weight", 60)),
        )
        height = st.number_input(
            "Height (cm)",
            min_value=0.0,
            max_value=250.0,
            step=0.1,
            value=float(general.get("height", 165)),
        )
        genders = ["Male", "Female", "Other"]
        default_gender = general.get("gender", "Male")
        gender_index = genders.index(default_gender) if default_gender in genders else 0
        gender = st.radio(
            "Gender",
            genders,
            index=gender_index
        )
        activities = (
            "Sedentary",
            "Lightly Active",
            "Moderately Active",
            "Very Active",
            "Super Active",
        )
        default_activity = general.get("activity_level", "Moderately Active")
        activity_index = activities.index(default_activity) if default_activity in activities else 2
        activity_level = st.selectbox(
            "Activity Level",
            activities,
            index=activity_index,
        )

        personal_data_submit = st.form_submit_button("Save")
        if personal_data_submit:
            if all([name, age, weight, height, gender, activity_level]):
                with st.spinner():

                    # Save the data to the database
                    st.session_state.profile = update_personal_info(
                        profile,
                        "general", # update type 
                        name=name,
                        weight=weight,
                        height=height,
                        gender=gender,
                        age=age,
                        activity_level=activity_level,
                    )
                    st.success("Information saved.")
            else:
                st.warning("Please fill in all of the data fields.")

def forms():
    if "profile" not in st.session_state:
    # st.session_state is a place where you can store info that can be shared between different components
        profile_id = 1
        profile = get_profile(profile_id)
        if not profile:
            profile_id, profile = create_profile(profile_id)

        st.session_state.profile = profile
        st.session_state.profile_id = profile_id

    if "notes" not in st.session_state:
        st.session_state.notes = get_notes(st.session_state.profile_id)

    personal_data_form()

if __name__ == "__main__":
    forms()