import streamlit as st
import pandas as pd
from datetime import datetime

# ------------------- Home Page -------------------
def home_page():
    st.title('Welcome to the company page with general info')
    st.write('This is a demo multi page app built with Streamlit')
    
    # Display some quick stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric('Total employees', '1,247', '+12')
    with col2:
        st.metric('Open positions', '18', '+3')
    with col3:
        st.metric('Applications', '342', '+28')
    
    st.divider()
    st.info('Use the side bar to navigate between the pages')

# ------------------- Apply Page -------------------
def apply_page():
    '''Display the application form'''
    st.title('Submit your application here')
    st.caption('Make sure to fill in all the details')

    # Use st.form to batch inputs and prevent rerun errors
    with st.form(key='application_form'):
        # Personal Information
        st.subheader('Personal Information')
        full_name = st.text_input('Full name', placeholder='John Doe')
        email = st.text_input('Email address', placeholder='doejohn@gmail.com')
        phone = st.text_input('Phone number', placeholder='eg +256...')
        
        # Job Details
        st.subheader('Job Information')
        position = st.selectbox('Position Applied for', ['Software Engineer', 'Data Analyst'])
        experience = st.slider('Years of experience', 0, 20, 2)
        
        # Application Details
        st.subheader("Application details")
        cover_letter = st.text_area('Cover letter', height=150)
        cv_upload = st.file_uploader('Upload your CV in PDF format', type=['pdf'])
        
        # Terms and Submit
        agree = st.checkbox('I confirm that all the information given above is True')
        if agree:
            st.caption('False Information if discovered may lead to IMMEDIATE DISQUALIFICATION, or revoking of the job if already given')
        
        submitted = st.form_submit_button('Submit application')
        
        # Process the submission
        if submitted:
            if not full_name or not email:
                st.error('Full name and email are required')
            elif not agree:
                st.warning('Please confirm the terms to submit')
            else:
                # Save to session state (temporary storage)
                if 'applications' not in st.session_state:
                    st.session_state.applications = []
                
                # Capture CV filename (or None if not uploaded)
                cv_filename = cv_upload.name if cv_upload else None
                
                st.session_state.applications.append({
                    'name': full_name,
                    'email': email,
                    'phone': phone,
                    'position': position,
                    'experience': experience,
                    'cover_preview': cover_letter[:100] + '...',  # Preview only
                    'cv_file': cv_filename,  # Store the filename so admin knows it was uploaded
                    'submitted_at': datetime.now().strftime('%Y-%m-%d %H:%M')
                })
                
                # Success message now includes CV status
                if cv_filename:
                    st.success(f'✅ Application submitted successfully for {full_name}! CV received: {cv_filename}')
                else:
                    st.success(f'✅ Application submitted successfully for {full_name}! (No CV attached)')
                
                st.balloons()  # Fun celebration

# ------------------- Admin Page -------------------
def page_admin():
    '''Display the admin dashboard with all the applications'''
    st.title('Admin Dashboard')
    
    # --- FIX 3: Added a clear hint for the demo password ---
    st.caption("🔑 Demo password: `admin123`")
    password = st.text_input('Enter the Admin password', type='password')
    
    if password == 'admin123':
        st.success('Access Granted')
        
        if 'applications' not in st.session_state or not st.session_state.applications:
            st.warning('No applications submitted yet')
            return
        
        # Convert to dataframe for display
        df = pd.DataFrame(st.session_state.applications)
        st.subheader(f'Total applications: {len(df)}')
        
        # Display an interactive table
        st.dataframe(df, use_container_width=True)
        
        # Download CSV
        csv = df.to_csv(index=False)
        st.download_button(
            label='Download all as CSV',
            data=csv,
            file_name='applications_export.csv',
            mime='text/csv'
        )
        
        # Individual view
        st.subheader('View Individual Applicant')
        selected = st.selectbox('Select applicant', df['name'].tolist())
        row = df[df['name'] == selected].iloc[0]
        st.json(row.to_dict())
        
    else:
        # --- FIX 1: Replaced sys.exit() with graceful Streamlit stop ---
        st.warning('Access Denied. Please enter the correct password.')
        st.stop()  # Stops rendering the rest of the page without crashing the server

# ------------------- About Page -------------------
def page_about():
    st.title("About This App")
    st.markdown("""
    ## Company Application Portal

    This application was built using **Streamlit** to simplify the recruitment process.

    ### Features
    - 🏠 Home page with company statistics
    - 📝 Job application form
    - 🔒 Admin dashboard for viewing applications
    - 📥 Download applications as a CSV file

    The system promotes **efficiency, transparency, and fairness** throughout the recruitment process.
    """)
    st.divider()
    st.write("**Developer:** Mastermind Technologies")
    st.write("**Version:** 1.0")
    st.write(f"**Last Updated:** {datetime.now().strftime('%d %B %Y, %I:%M %p')}")
    st.divider()
    st.success("Thank you for using our Company Application Portal!")
    st.caption("© 2026 Mastermind Technologies. All rights reserved.")

# ------------------- Navigation -------------------
home_page = st.Page(home_page, title='Home')
apply_page = st.Page(apply_page, title='Apply')
admin_page = st.Page(page_admin, title='Admin')
about_page = st.Page(page_about, title='About')

pg = st.navigation([home_page, apply_page, admin_page, about_page])
pg.run()
