from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *

urlpatterns = [
    # ---------------- AUTH ---------------- #
    path("login/", MyTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("logout/", logout_view, name="token_logout"),

    # --------------- PROPERTY CRUD ---------------- #
    path("property/<str:step>/", PropertyStepView.as_view()),
    path("property-create/", PropertyCreateView.as_view()),
    path("property-update/<int:pk>/", PropertyUpdateView.as_view()),
    path("property-delete/<int:pk>/", PropertyDeleteView.as_view()),
    path("property-list/<int:user>/", PropertyListView.as_view()),

    # --------------- PROPERTY FILTERS -------------- #
    path("properties/", AllPropertiesView.as_view()),
    path("properties/commercial/", PropertyByCommercialView.as_view()),
    path("properties/country/<int:country_id>/", PropertyByCountryView.as_view()),
    path("properties/type/<int:looking_to>/", PropertyByTypeView.as_view()),
    path("properties/propertytype/<int:property_type_id>/", PropertyByPropertyTypeView.as_view()),
    path("properties/agent/<int:agent_id>/", PropertyByAgentView.as_view()),
    path("properties/company/<int:company_id>/", PropertyByCompanyView.as_view()),

    # --------------- AMENITIES -------------- #
    path("amenity/<int:amenity_id>/", AmenityById.as_view()),
    path("propertyamenity/<int:property_id>/", PropertyAmenityList.as_view()),

    # --------------- LOCATION --------------- #
    path("search-location/", search_location),
    path("reverse-location/", reverse_location),
    path("filter-by-location/", filter_by_location),

    # --------------- STATUS --------------- #
    path("update-status/", update_status),

    # --------------- DETAIL --------------- #
    path("property/detail/<str:ptype>/<int:pid>/", property_detail_api),

    # --------------- GET DATA FOR POST FORM --------------- #
    path("companies/", company_list),
    path("property-types/", property_type_list),
    path("amenities/", amenity_list),

    # --------------- PROPERTY CREATE BY CATEGORY --------------- #
    path("propertyCR/create/", create_property),
    path("business/create/", create_business_for_sale),
    path("pg/create/", create_pg_property),
    path("agriculture/create/", create_agriculture_property),
    path("holiday/create/", create_holiday_property),

    # ---------------- AGENT ---------------- #
    path("agent/create/", create_agent),
    path("agent/", get_agents),
    path("agent/<int:id>/", get_agent_detail),

    # ---------------- REGISTER USER ---------------- #
    path("users/", RegisterUserListAPIView.as_view()),
    path("send-otp/", SendOTPAPIView.as_view()),
    path("verify-otp/", VerifyOTPAPIView.as_view()),
    path("users/<int:pk>/", RegisterUserRetrieveAPIView.as_view()),
    path("users/<int:pk>/update/", RegisterUserUpdateAPIView.as_view()),
    path("users/<int:pk>/delete/", RegisterUserDeleteAPIView.as_view()),
]
