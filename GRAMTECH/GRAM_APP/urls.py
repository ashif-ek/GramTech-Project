
from django.contrib import admin
from django.urls import path, include

from GRAM_APP import views

urlpatterns = [
    path('', views.login),
    path('logout', views.logout),

#===================================================================================
#                               ADMIN
#===================================================================================
    path('verifypanchayath', views.verifypanchayath),
    path('verifyuser',views.verifyuser),
    path('viewpanchayath',views.viewpanchayath),
    path('adminhome',views.adminhome),
    path('rating', views.rating),
    path('service', views.service),
    path('userblockandunblock', views.userblockandunblock),
    path('userregister', views.userregister),
    path('blockandunblockauthority', views.blockandunblockauthority),
    path('login_post', views.login_post),
    path('viewemergencynumber', views.viewemergencynumber),
    path('viewvoteandverify', views.viewvoteandverify),
    path('blockorunblockpanchayath', views.blockorunblockpanchayath),
#admin block or unblock user and authority
    path('block_user/<id>', views.block_user),
    path('unblock_user/<id>', views.unblock_user),
    path('block_authority/<lid>', views.block_authority),
    path('unblock_authority/<lid>', views.unblock_authority),
    path('block_panchayath/<lid>', views.block_panchayath),
    path('unblock_panchayath/<lid>', views.unblock_panchayath),
#change password admin
    path('change_password', views.change_password),
    path('change_passwordPOst', views.change_passwordPOst),

    path('admin_viewandapprovesuggestions', views.admin_viewandapprovesuggestions),
    path('admin_most_voted_suggestions', views.admin_most_voted_suggestions),
    path('statistics_view', views.statistics_view),

#===================================================================================
#                               HIGHAUTHORITY
#===================================================================================
    path('addauthorityPost', views.addauthorityPost),
    path('h_profile', views.h_profile),
    path('home', views.home),
    path('ratingpanchayath', views.ratingpanchayath),
    path('register', views.register),
    path('viewandapprovesuggestions', views.viewandapprovesuggestions),
    path('viewcomplaintsagainstpanchayath', views.viewcomplaintsagainstpanchayath),
    path('viewcomplaintsandsendreply', views.viewcomplaintsandsendreply),
    path('viewpanchayathandtakeaction/<id>', views.viewpanchayathandtakeaction),
    path('sendreplypost', views.sendreplypost),
    path('ratingpanchayath_post', views.ratingpanchayath_post),
#change password highauthority
    path('hchange_password', views.hchange_password),
    path('hchange_passwordPOst', views.hchange_passwordPOst),

    path('highauthority_view_images', views.highauthority_view_images),
    path('authority_most_voted_suggestions', views.authority_most_voted_suggestions),
    path('h_statistics_view', views.h_statistics_view),

#===================================================================================
#                               PANCHAYATH
#===================================================================================

    path('p_profile', views.p_profile),
    path('approvedservicerequest', views.approvedservicerequest),
    path('manageservice', views.manageservice),
    path('Panchayathhome', views.Panchayathhome),
    path('senddevelopmentdetails', views.senddevelopmentdetails),
    path('sendnotification', views.sendnotification),
    path('viewcomplaintsandforward', views.viewcomplaintsandforward),
    path('viewdevelopmentdetals', views.viewdevelopmentdetals),
    path('viewservices', views.viewservices),
    path('addpanchayath', views.addpanchayath),
    path('addPanchayathPost', views.addPanchayathPost),
    path('viewemergencynumber', views.viewemergencynumber),
    path('delete_panchayath/<lid>', views.delete_panchayath),
    path('edit_panchayath/<lid>', views.edit_panchayath),
    path('editPanchayathPost', views.editPanchayathPost),
#change password panchayth
    path('pchange_password', views.pchange_password),
    path('pchange_passwordPOst', views.pchange_passwordPOst),
#panchayath manage emergencynumber
    path('addemergencynumbers', views.addemergencynumbers),
    path('addemergencynumbersPost', views.addemergencynumbersPost),
    path('edit_emergencynumbers/<lid>', views.edit_emergencynumbers),
    path('editemergencynumbersPost', views.editemergencynumbersPost),
    path('delete_emergencynumbers/<lid>', views.delete_emergencynumbers),
    path('pan_viewemergencynumber', views.pan_viewemergencynumber),
#panchayath manage service
    path('addservices', views.addservices),
    path('addservicesPost', views.addservicesPost),
    path('edit_Service/<id>', views.edit_Service),
    path('editservicesPost', views.editservicesPost),
    path('delete_Service/<id>', views.delete_Service),

    path('approve_service_req/<id>', views.accept_service_req),
    path('reject_service_req/<id>', views.reject_service_req),
    path('senddevelopmentdetails', views.senddevelopmentdetails),

    path('accept_service/<lid>', views.accept_service),
    path('reject_service/<id>', views.reject_service),
    path('rating/<id>', views.rating),
# panchayath manage notifications
    path('send_notificationsPost', views.send_notificationsPost),
    path('edit_notifications/<lid>', views.edit_notifications),
    path('edit_notification_Post', views.edit_notification_Post),
    path('delete_notifications/<lid>', views.delete_notifications),
    path('pan_view_notifications', views.pan_view_notifications),
    path('reply', views.reply),
    # path('accept_suggestions/<id>', views.accept_suggestions),
    # path('reject_suggestions/<id>', views.reject_suggestions),
    path('about_us', views.about_us),

#user send issues to panchayath, either reply or forward to authority
    path('viewcomplaintsandforwardpost', views.viewcomplaintsandforwardpost),
    path('reply_panchaythcomplaint/<id>', views.reply_panchaythcomplaint),
    # path('preply', views.preply),
    path('prating', views.prating),
    path('forward/<id>', views.forward),
    path('defineforwardPOst', views.defineforwardPOst),
    path('panchayathaddsuggestionPOst', views.panchayathaddsuggestionPOst),
#view complaints and send reply to panchayath
    path('viewpanchayathandtakeaction/<id>', views.viewpanchayathandtakeaction),
    path('sendreplytopanjayath/<id>', views.sendreplytopanjayath),
    path('sendreplytopanchayathpost', views.sendreplytopanchayathpost),
    path('panchayath_view_images', views.panchayath_view_images),
    path('pan_view_notifications', views.pan_view_notifications),
#manage suggestions
    path('accept_reject_suggestions', views.accept_reject_suggestions),
    path('accept_suggestion/<id>', views.accept_suggestion),
    path('reject_suggestion/<id>', views.reject_suggestion),
    path('delete_suggestion/<lid>', views.delete_suggestion),
    path('most_voted_suggestions', views.most_voted_suggestions),
    path('p_statistics_view', views.p_statistics_view),

#===================================================================================
#                               USER
#===================================================================================
    path('user_register', views.user_register),
    path('andlogin', views.andlogin),
    path('user_view_service', views.user_view_service),
    path('service_request', views.service_request),
    path('send_complaint', views.send_complaint),
    path('view_panchayath_complaint', views.view_panchayath_complaint),
    path('send_issues', views.send_issues),
    path('view_issues', views.view_issues),
    path('view_vote_suggetions', views.view_vote_suggetions),
    path('/view_emergencynumber', views.view_emergencynumber),
    path('view_notification', views.view_notification),
    path('view_rating', views.view_rating),
    path('send_rating', views.send_rating),
    path('view_notification', views.view_notification),
    path('request_status', views.request_status),
    path('view_pachayath', views.view_pachayath),

    # path('view_pachayath', views.view_pachayath),
    path('/em_view_profile', views.em_view_profile),
    path('/edit_profile', views.edit_profile),
    path('submit_vote', views.submit_vote),
    path('pviewandapprovesuggestions', views.pviewandapprovesuggestions),
    path('h_view_rating', views.h_view_rating),
    path('user_view_rating', views.user_view_rating),
    path('/view_file_upload', views.view_file_upload),
    path('send_file_upload', views.send_file_upload),
    path('admin_view_images', views.admin_view_images),

    path('own_view_rating', views.own_view_rating),
    path('user_delete_rating', views.user_delete_rating),
    path('/whole_view_file_upload', views.whole_view_file_upload),
    path('/user_delete_uploads', views.user_delete_uploads),
    path('/submit_data', views.submit_data),

    path('forward_issues', views.forward_issues),
    path('view_panchayath', views.view_panchayath),

    path('image_feed', views.image_feed),
    path('view_image_feed', views.view_image_feed),
    path('adddimagefeedPost', views.adddimagefeedPost),
    path('submit_votes', views.submit_votes),
    path('delete_image_feed/<id>', views.delete_image_feed),

    path('user_view_feed_image', views.user_view_feed_image),

    path('most_voted_suggestions', views.most_voted_suggestions),
    path('pan_recive_reply_from_authority', views.pan_recive_reply_from_authority),
    # path('forgot_password', views.forgot_password),
    path('/user_view_vote_result', views.user_view_vote_result),

    path('user_delete_issues', views.user_delete_issues),
    path('user_delete_complaint', views.user_delete_complaint),

    path('admin_add_area', views.admin_add_area),
    path('admin_add_areaPost', views.admin_add_areaPost),







]


