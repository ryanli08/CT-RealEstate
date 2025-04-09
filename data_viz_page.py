import streamlit as st
import streamlit.components.v1 as components

def show_dashboard_page():
    st.title("Connecticut Real Estate Market Analysis")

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

    ##################
    # Streamlit Layout
    ##################

    # Dashboard 1
    st.markdown("### Number of Homes Sold in Connecticut by Town")
    # No internal scroll, so scrolling=False. Increase 'height' if needed.
    components.html(dashboard1, height=1300, scrolling=False)

    # Dashboard 2
    st.markdown("### Map - Sale Amount")
    components.html(dashboard2, height=1300, scrolling=False)

    # Dashboard 3
    st.markdown("### Map - Sales Ratio")
    components.html(dashboard3, height=1300, scrolling=False)

    st.write(
        "Tip: If part of a dashboard is still cut off, try increasing `height` "
        "in `components.html(...)` or adjust the `vizElement.style.height` "
        "in the embedded HTML snippet."
    )