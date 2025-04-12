import streamlit as st
import streamlit.components.v1 as components

def show_dashboard_page():
    st.title("Connecticut Real Estate Market Analysis")

    st.write("""
    Welcome to the interactive dashboard offering key insights into Connecticut’s real estate market. 
    Navigate through home sales trends, sale amount maps, and sales ratio analysis using the sidebar.
    """)
    
    st.sidebar.header("Navigation")
    pages = ["Home Sales", "Sale Amount Map", "Sales Ratio Map", "Insights", "About"]
    selection = st.sidebar.radio("Jump to Section", pages)

    # 1) Number of Homes Sold in Connecticut by Town
    dashboard1 = """
    <div class='tableauPlaceholder' id='viz1744165815672' style='position: relative'>
    <noscript>
        <a href='#'>
        <img alt='Number of Homes Sold in Connecticut by Town ' 
            src='https://public.tableau.com/static/images/Re/Real_Estate_Histogram_17428756426020/Dashboard1/1_rss.png'
            style='border: none' />
        </a>
    </noscript>
    <object class='tableauViz' style='display:none;'>
        <param name='host_url' value='https%3A%2F%2Fpublic.tableau.com%2F' />
        <param name='embed_code_version' value='3' />
        <param name='site_root' value='' />
        <param name='name' value='Real_Estate_Histogram_17428756426020/Dashboard1' />
        <param name='tabs' value='no' />
        <param name='toolbar' value='yes' />
        <param name='static_image' value='https://public.tableau.com/static/images/Re/Real_Estate_Histogram_17428756426020/Dashboard1/1.png' />
        <param name='animate_transition' value='yes' />
        <param name='display_static_image' value='yes' />
        <param name='display_spinner' value='yes' />
        <param name='display_overlay' value='yes' />
        <param name='display_count' value='yes' />
        <param name='language' value='en-US' />
        <param name='filter' value='publish=yes' />
    </object>
    </div>
    <script type='text/javascript'>
    var divElement = document.getElementById('viz1744165815672');
    var vizElement = divElement.getElementsByTagName('object')[0];
    // Force full width and a taller fixed height:
    vizElement.style.width = '100%';
    vizElement.style.height = '1200px';

    var scriptElement = document.createElement('script');
    scriptElement.src = 'https://public.tableau.com/javascripts/api/viz_v1.js';
    vizElement.parentNode.insertBefore(scriptElement, vizElement);
    </script>
    """

    # 2) Map - Sale Amount
    dashboard2 = """
    <div class='tableauPlaceholder' id='viz1744165866101' style='position: relative'>
    <noscript>
        <a href='#'>
        <img alt='Dashboard 2 ' 
            src='https://public.tableau.com/static/images/Ma/Map-SaleAmount/Dashboard2/1_rss.png'
            style='border: none' />
        </a>
    </noscript>
    <object class='tableauViz' style='display:none;'>
        <param name='host_url' value='https%3A%2F%2Fpublic.tableau.com%2F' />
        <param name='embed_code_version' value='3' />
        <param name='site_root' value='' />
        <param name='name' value='Map-SaleAmount/Dashboard2' />
        <param name='tabs' value='no' />
        <param name='toolbar' value='yes' />
        <param name='static_image' value='https://public.tableau.com/static/images/Ma/Map-SaleAmount/Dashboard2/1.png' />
        <param name='animate_transition' value='yes' />
        <param name='display_static_image' value='yes' />
        <param name='display_spinner' value='yes' />
        <param name='display_overlay' value='yes' />
        <param name='display_count' value='yes' />
        <param name='language' value='en-US' />
    </object>
    </div>
    <script type='text/javascript'>
    var divElement = document.getElementById('viz1744165866101');
    var vizElement = divElement.getElementsByTagName('object')[0];
    // Force full width and a taller fixed height:
    vizElement.style.width = '100%';
    vizElement.style.height = '1200px';

    var scriptElement = document.createElement('script');
    scriptElement.src = 'https://public.tableau.com/javascripts/api/viz_v1.js';
    vizElement.parentNode.insertBefore(scriptElement, vizElement);
    </script>
    """

    # 3) Map - Sales Ratio
    dashboard3 = """
    <div class='tableauPlaceholder' id='viz1744165879265' style='position: relative'>
    <noscript>
        <a href='#'>
        <img alt='Dashboard 1 '
            src='https://public.tableau.com/static/images/Ma/Map-SalesRatio/Dashboard1/1_rss.png'
            style='border: none' />
        </a>
    </noscript>
    <object class='tableauViz' style='display:none;'>
        <param name='host_url' value='https%3A%2F%2Fpublic.tableau.com%2F' />
        <param name='embed_code_version' value='3' />
        <param name='site_root' value='' />
        <param name='name' value='Map-SalesRatio/Dashboard1' />
        <param name='tabs' value='no' />
        <param name='toolbar' value='yes' />
        <param name='static_image' value='https://public.tableau.com/static/images/Ma/Map-SalesRatio/Dashboard1/1.png' />
        <param name='animate_transition' value='yes' />
        <param name='display_static_image' value='yes' />
        <param name='display_spinner' value='yes' />
        <param name='display_overlay' value='yes' />
        <param name='display_count' value='yes' />
        <param name='language' value='en-US' />
    </object>
    </div>
    <script type='text/javascript'>
    var divElement = document.getElementById('viz1744165879265');
    var vizElement = divElement.getElementsByTagName('object')[0];
    // Force full width and a taller fixed height:
    vizElement.style.width = '100%';
    vizElement.style.height = '1200px';

    var scriptElement = document.createElement('script');
    scriptElement.src = 'https://public.tableau.com/javascripts/api/viz_v1.js';
    vizElement.parentNode.insertBefore(scriptElement, vizElement);
    </script>
    """


    if selection == "Home Sales":
        st.header("Number of Homes Sold in Connecticut by Town")
        st.write("Explore the distribution of home sales across Connecticut towns.")
        components.html(dashboard1, width=1900, height=1300, scrolling=False)

    elif selection == "Sale Amount Map":
        st.header("Map - Sale Amount")
        st.write("Visualize sale amounts across Connecticut with this interactive map.")
        components.html(dashboard2, width=1900, height=1300, scrolling=False)

    elif selection == "Sales Ratio Map":
        st.header("Map - Sales Ratio")
        st.write("Analyze the sales ratio across regions in Connecticut.")
        components.html(dashboard3, width=1900, height=1300, scrolling=False)

    elif selection == "Insights":
        st.header("Insights & Analysis")
        st.markdown("""
        **Key Observations:**
        - Home sales vary significantly across different towns.
        - The sale amount map highlights hotspots and market trends.
        - Sales ratio analysis provides perspective on regional performance.
        """)
        st.write("Additional interactive elements or future deep-dives into the data can be implemented in this section.")

    elif selection == "About":
        st.header("About This Study")
        st.markdown("""
        **List of Innovations:**  
        1. The project leverages interactive data visualization to transform complex real estate data into intuitive visual formats - such as charts, geographic maps, and histograms – making it easier for users to grasp market trends and gain property-specific insights.
        2. Our platform integrates machine learning techniques, including neural networks, gradient boosting, and ridge regression to predict real estate prices. By comparing multiple models, it ensures the overall best accuracy and reliability in property valuation predictions. 
        3. It is customized specifically for the Connecticut real estate market, combining detailed historical data with robust forecasting tools to provide localized, actionable insights for buyers, sellers, policymakers, etc.         
        
        **Data Sources:**  
        The primary dataset used in this study is [“Real Estate Sales 2001-2022 GL”](https://data.ct.gov/Housing-and-Development/Real-Estate-Sales-2001-2022-GL/5mzw-sjtu/about_data), published by the Connecticut Office of Policy and Management.  
        It contains 1,097,629 records across 14 columns, with a total file size of 125.2 MB.
        
        **Created By:**  
        Sirui Tang, Xiaoyu Fu, Ryan Li, Ankur Sanghi, Neil Thayamballi
        """)