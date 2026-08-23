#!/usr/bin/env python
# coding: utf-8

# In[ ]:


# sample code for building multi page apps
import streamlit as st
import pandas as pd
import sys
from datetime import datetime
#page home 
def home_page():
    st.title('Welcome to the company page with general info')
    st.write('  This is a demo multi page app built with Streamlit')
    # displlay some quick stats
    col1,col2,col3=st.columns(3)
    with col1:
        st.metric('Total employees','1,247','+12')
    with col2:
        st.metric('Open positions','18','+3')
    with col3:
        st.metric('Applications','342','+28')
    st.divider()
    st.info('Use the side bar to navigate between the pages')
# application page
def apply_page():
    '''Display the application form'''
    st.title('Sumit your application here')
    st.caption('Make sure to fill in all the details')
    # use st.form to batch inputs and prevent rerun errors
    with st.form(key='application_form'):
        # personal information 
        st.subheader('Personal Information')
        full_name=st.text_input('Full name',placeholder='John Doe')
        email=st.text_input('Email address',placeholder='doejohn@gmail.com')
        phone=st.text_input('Phone number',placeholder='eg +256...')
        
        #jo details
        st.subheader('Job Information ')
        position=st.selectbox('Position Appliled for',['Software Engineer','Data Analyst'])
        experience=st.slider('Years of experience',0,20,2)
        
        # application details
        st.subheader("Application details")
        cover_letter=st.text_area('Cover letter',height=150)
        cv_upload=st.file_uploader('Upload your hand written  CV in pdf format')
        # terms and submit
        
        agree=st.checkbox('I confirm that all the information given above is True')
        if agree:
            st.caption(' False Information if discovered may lead to IMMEDIATE DISQAULIFICATION,or revocking of the job if already given')
        # submit button the form inside the         
        submitted=st.form_submit_button('Submit application')
        # process the submission
        if submitted:
            if not full_name  or not email :
                st.error('Full name and email are required')
            elif not agree:
                st.warning('Please confirm the terms to sunmit')
            else:
                # save to session state(temporary storage)
                if 'applications' not in st.session_state:
                    st.session_state.applications=[]
                st.session_state.applications.append({
                    'name':full_name,
                    'email':email,
                    'phone':phone,
                    'position':position,
                    'cover':cover_letter[:100]+'...',# preview only
                    'submitted at':datetime.now().strftime('%Y-%m-%d %H:%M')
                    
                    
                })
                st.success(f'Application submitted success fully for {full_name} !')
                st.balloons()# Fun celebration if submitted  sucessfully
    #admin page , page three, view all applications 
def page_admin():
    '''Display  the admin dash board with all the applications'''
    st.title('Admin Dashboard')        
    #simple password protrection
    password=st.text_input('Enter the Admin password',type='password')
    if password=='admin123':
        st.success('Access Granted')
        # check if we have any applications
        if 'applications' not in st.session_state or not st.session_state.applications:
            st.warning('No applications submitted yet')
            return
        # convert to dataframe for display
        df=pd.DataFrame(st.session_state.applications)
        st.subheader(f'Total applications:\n {len(df)}')
        # display an interactive table
        st.dataframe(df,use_container_width=True)
        # download csv
        csv=df.to_csv(index=False)
        st.download_button(label='Download all as CSV',data=csv,file_name='Applications',mime='text/csv')
        
        # individual view
        st.subheader('View Individual')
        selected=st.selectbox('Seleced applicant',df['name'].tolist())
        row=df[df['name']==selected].iloc[0]
        st.json(row.to_dict())
    else:
        st.warning('Access denied')
        sys.exit('Enter the right password to access the applications')
# ---------------- About Page ----------------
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
            
            

# page 4
    #Navigation     
home_page=st.Page(home_page,title='Home')
apply_page=st.Page(apply_page,title='Apply')
admin_page=st.Page(page_admin,title='Admin')
about_page=st.Page(page_about,title='About')
# run the selected page
pg=st.navigation([home_page,apply_page,admin_page,about_page])
pg.run()

