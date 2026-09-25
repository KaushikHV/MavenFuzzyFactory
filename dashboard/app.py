from dash import Dash, html, dcc, Input, Output

from revenue import revenue_page
from marketing import marketing_page
from website import website_page
from product import product_page
from customer import customer_page
from ab_testing import ab_testing_page


# ============================================================
# CREATE DASH APPLICATION
# ============================================================

app = Dash(
    __name__,
    title="Maven Fuzzy Factory Analytics"
)

server = app.server


# ============================================================
# TOP NAVIGATION / HEADER
# SOFT BLUE THEME
# ============================================================

header = html.Div(
    [

        # ----------------------------------------------------
        # BRAND
        # ----------------------------------------------------

        html.Div(
            [

                html.H2(
                    "Maven Fuzzy Factory",
                    className="header-title"
                ),

                html.P(
                    "E-Commerce Web Analytics",
                    className="header-subtitle"
                )

            ],
            className="header-brand"
        ),


        # ----------------------------------------------------
        # DASHBOARD NAVIGATION
        # ----------------------------------------------------

        html.Div(
            [

                html.P(
                    "DASHBOARD",
                    className="header-section-title"
                ),

                dcc.Dropdown(
                    id="page-selector",

                    options=[
                        {
                            "label": "Revenue & Sales",
                            "value": "revenue"
                        },
                        {
                            "label": "Marketing",
                            "value": "marketing"
                        },
                        {
                            "label": "Website Performance",
                            "value": "website"
                        },
                        {
                            "label": "Customer Analysis",
                            "value": "customer"
                        },
                        {
                            "label": "Product Analysis",
                            "value": "product"
                        },
                        {
                            "label": "A/B Testing",
                            "value": "ab_testing"
                        }
                    ],

                    value="revenue",

                    clearable=False,

                    className="dashboard-dropdown"
                )

            ],

            className="header-navigation"
        ),


        # ----------------------------------------------------
        # TECHNOLOGY
        # ----------------------------------------------------

        html.Div(
            [

                html.P(
                    "Maven Fuzzy Factory",
                    className="header-footer-title"
                ),

                html.P(
                    "SQL + Python + Dash + Plotly",
                    className="header-footer-text"
                )

            ],

            className="header-tech"
        )

    ],

    className="top-header"
)


# ============================================================
# MAIN CONTENT
# ============================================================

content = html.Div(
    id="page-content",
    className="content"
)


# ============================================================
# APPLICATION LAYOUT
# ============================================================

app.layout = html.Div(
    [

        header,

        content

    ],

    className="app-container"
)


# ============================================================
# PLACEHOLDER PAGE
# ============================================================

def placeholder_page(title, description):

    return html.Div(
        [

            html.Div(
                [

                    html.H1(
                        title,
                        className="page-title"
                    ),

                    html.P(
                        description,
                        className="page-description"
                    )

                ],

                className="page-header"
            ),


            html.Div(
                [

                    html.H3(
                        "Dashboard Section",
                        className="section-title"
                    ),

                    html.P(
                        "This section will use the existing SQL "
                        "views and display the results using Plotly.",
                        className="section-description"
                    )

                ],

                className="placeholder-card"
            )

        ],

        className="placeholder-page"
    )


# ============================================================
# PAGE NAVIGATION
# ============================================================

@app.callback(
    Output(
        "page-content",
        "children"
    ),

    Input(
        "page-selector",
        "value"
    )
)

def display_page(page):

    # --------------------------------------------------------
    # EXECUTIVE OVERVIEW
    # --------------------------------------------------------

    if page == "executive":

        return placeholder_page(
            "Executive Overview",
            "Overall business performance and key metrics."
        )


    # --------------------------------------------------------
    # REVENUE & SALES
    # --------------------------------------------------------

    elif page == "revenue":

        return revenue_page()


    # --------------------------------------------------------
    # MARKETING
    # --------------------------------------------------------

    elif page == "marketing":

        return marketing_page()


    # --------------------------------------------------------
    # WEBSITE PERFORMANCE
    # --------------------------------------------------------

    elif page == "website":

        return website_page()


    # --------------------------------------------------------
    # CUSTOMER ANALYSIS
    # --------------------------------------------------------

    elif page == "customer":

        return customer_page()


    # --------------------------------------------------------
    # PRODUCT ANALYSIS
    # --------------------------------------------------------

    elif page == "product":

        return product_page()


    # --------------------------------------------------------
    # A/B TESTING
    # --------------------------------------------------------

    elif page == "ab_testing":

        return ab_testing_page()


# ============================================================
# RUN APPLICATION
# ============================================================

if __name__ == "__main__":

    app.run(
        debug=True
    )