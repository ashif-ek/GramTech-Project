import json
from email.mime import image
from numbers import Number
from os import name
from django.contrib import auth
from django.contrib.auth.decorators import login_required

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
import datetime
from GRAM_APP.models import *

def login(request):
    return render(request, 'index.html')

def logout(request):
    auth.logout(request)
    return render(request, 'index.html')

def login_post(request):
    username = request.POST['textfield']
    password = request.POST['textfield2']
    try:
        a = login_table.objects.get(usermame=username, password=password)
        request.session['lid'] = a.id

        if a.type == 'admin':
            ob1 = auth.authenticate(username="admin",password="admin")
            if ob1 is not None:
                auth.login(request,ob1)
            messages.success(request, 'ADMIN logged in....')
            return redirect('/adminhome')
        elif a.type == 'panchayath':
            ob1 = auth.authenticate(username="admin", password="admin")
            if ob1 is not None:
                auth.login(request, ob1)
            messages.success(request, 'PANCHAYATH logged in....')
            return redirect('/Panchayathhome')
        elif a.type == 'highauthority':
            ob1 = auth.authenticate(username="admin", password="admin")
            if ob1 is not None:
                auth.login(request, ob1)
            messages.success(request, 'HIGH AUTHORITY logged in....')
            return redirect('/home')
        else:
            messages.error(request, 'INVALID username or password...')
            return redirect('/')
    except login_table.DoesNotExist:
        messages.error(request, 'NO USER FOUND........')
        return redirect('/')

"""
=====================================================================================================================
                                      ADMIN MODULE
=====================================================================================================================
"""


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from django.db.models import Sum, Count  # Added for vote aggregation

# Ensure models like service_table, user_table, etc., are imported as needed
# Assuming they are defined elsewhere in the project

@login_required(login_url='/')
def verifypanchayath(request):
    """Render the Panchayath verification page."""
    return render(request, 'admin/Accept & Reject Panchayath.html')

@login_required(login_url='/')
def verifyuser(request):
    """Render the user verification page."""
    return render(request, 'admin/admin add.html')

@login_required(login_url='/')
def adminhome(request):
    """Display admin dashboard with service and user statistics."""
    today = timezone.now().date()
    yesterday = today - datetime.timedelta(days=1)

    # Calculate service counts and percentage increase
    service_count = service_table.objects.filter(date=today).count()
    yesterday_service_count = service_table.objects.filter(date=yesterday).count()
    service_increase_percentage = (
        round(((service_count - yesterday_service_count) / yesterday_service_count * 100), 2)
        if yesterday_service_count > 0 else 0
    )

    # Calculate service request counts and percentage increase
    service_request_count = servicerequest_table.objects.filter(date=today).count()
    yesterday_request_count = servicerequest_table.objects.filter(date=yesterday).count()
    service_request_increase_percentage = (
        round(((service_request_count - yesterday_request_count) / yesterday_request_count * 100), 2)
        if yesterday_request_count > 0 else 0
    )

    # Total counts for users, panchayaths, and authorities
    total_users = user_table.objects.count()
    total_panchayaths = panchayath_table.objects.count()
    total_authorities = authority_table.objects.count()

    context = {
        'service_count': service_count,
        'service_request_count': service_request_count,
        'service_increase_percentage': service_increase_percentage,
        'service_request_increase_percentage': service_request_increase_percentage,
        'total_users': total_users,
        'total_panchayaths': total_panchayaths,
        'total_authorities': total_authorities,
    }
    return render(request, 'admin/index2.html', context)

@login_required(login_url='/')
def rating(request):
    """Display all ratings in the admin panel."""
    ratings = rating_table.objects.all()
    return render(request, 'admin/rating.html', {'data': ratings})

@login_required(login_url='/')
def service(request):
    """Display all services in the admin panel."""
    services = service_table.objects.all()
    return render(request, 'admin/service.html', {'data': services})

@login_required(login_url='/')
def userblockandunblock(request):
    """Render page to block/unblock users."""
    users = user_table.objects.all()
    return render(request, 'admin/user block and unblock.html', {'data': users})

@login_required(login_url='/')
def userregister(request):
    """Render user registration page for admin."""
    return render(request, 'admin/user register.html')

@login_required(login_url='/')
def blockorunblockpanchayath(request):
    """Render page to block/unblock panchayaths."""
    panchayaths = panchayath_table.objects.all()
    return render(request, 'admin/block_or_unblock_panchayath.html', {'data': panchayaths})

@login_required(login_url='/')
def blockandunblockauthority(request):
    """Render page to block/unblock authorities."""
    authorities = authority_table.objects.all()
    return render(request, 'admin/block and unblock authority.html', {'data': authorities})

@login_required(login_url='/')
def viewvoteandverify(request):
    """Display votes for verification."""
    votes = vote_table.objects.all()
    return render(request, 'admin/viewvoteandverify.html', {'data': votes})

@login_required(login_url='/')
def viewemergencynumber(request):
    """Display emergency numbers."""
    emergency_numbers = emergencynumber_table.objects.all()
    return render(request, 'admin/viewemergencynumber.html', {'data': emergency_numbers})

# Block/Unblock Functions
@login_required(login_url='/')
def block_user(request, id):
    """Block a user by updating their status."""
    request.session['uid'] = id
    user = login_table.objects.get(id=id)
    user.type = 'block'
    user.save()
    messages.success(request, 'Blocked successfully....')
    return redirect('/userblockandunblock')

@login_required(login_url='/')
def unblock_user(request, id):
    """Unblock a user by updating their status."""
    request.session['uid'] = id
    user = login_table.objects.get(id=id)
    user.type = 'user'
    user.save()
    messages.success(request, 'Unblocked successfully....')
    return redirect('/userblockandunblock')

@login_required(login_url='/')
def block_authority(request, lid):
    """Block an authority by updating their status."""
    authority = login_table.objects.get(id=lid)
    authority.type = 'block'
    authority.save()
    messages.success(request, 'Blocked successfully....')
    return redirect('/blockandunblockauthority')

@login_required(login_url='/')
def unblock_authority(request, lid):
    """Unblock an authority by updating their status."""
    authority = login_table.objects.get(id=lid)
    authority.type = 'authority'
    authority.save()
    messages.success(request, 'Unblocked successfully....')
    return redirect('/blockandunblockauthority')

@login_required(login_url='/')
def block_panchayath(request, lid):
    """Block a panchayath by updating their status."""
    panchayath = login_table.objects.get(id=lid)
    panchayath.type = 'block'
    panchayath.save()
    messages.success(request, 'Blocked successfully....')
    return redirect('/blockorunblockpanchayath')

@login_required(login_url='/')
def unblock_panchayath(request, lid):
    """Unblock a panchayath by updating their status."""
    panchayath = login_table.objects.get(id=lid)
    panchayath.type = 'panchayath'
    panchayath.save()
    messages.success(request, 'Unblocked successfully....')
    return redirect('/blockorunblockpanchayath')

@login_required(login_url='/')
def admin_view_images(request):
    """Display all uploaded images."""
    images = file_upload_table.objects.all()
    return render(request, 'admin/images.html', {'data': images})

@login_required(login_url='/')
def change_password(request):
    """Render the change password page."""
    return render(request, 'admin/change_password.html')

@login_required(login_url='/')
def change_passwordPOst(request):
    """Handle password change request."""
    old = request.POST["previous_password"]
    newpwd = request.POST["new_password"]
    confmpwd = request.POST["confirm_password"]

    if newpwd == confmpwd:
        user = login_table.objects.filter(id=request.session["lid"], password=old)
        if user.exists():
            user.update(password=newpwd)
            messages.success(request, 'Password changed successfully')
            return redirect('/adminhome')
    messages.error(request, 'Password mismatch')
    return redirect('/change_password')

@login_required(login_url='/')
def accept_service(request, lid):
    """Accept a service."""
    service = service_table.objects.get(id=lid)
    service.status = 'accepted'
    service.save()
    messages.success(request, 'Accepted successfully....')
    return redirect('/service')

@login_required(login_url='/')
def reject_service(request, id):
    """Reject a service."""
    request.session['sid'] = id
    service = service_table.objects.get(id=id)
    service.status = 'rejected'
    service.save()
    messages.success(request, 'Rejected successfully....')
    return redirect('/service')

@login_required(login_url='/')
def admin_viewandapprovesuggestions(request):
    """Display approved suggestions."""
    suggestions = suggestion_table.objects.filter(status='accepted')
    return render(request, 'admin/view & approved suggestions.html', {'data': suggestions})

@login_required(login_url='/')
def admin_most_voted_suggestions(request):
    """Display the most voted suggestion and all votes."""
    votes = vote_table.objects.all().order_by('-date')

    # Get the suggestion with the highest total marks and vote count
    most_voted_suggestion = vote_table.objects.values('suggestions') \
        .annotate(total_marks=Sum('mark'), vote_count=Count('id')) \
        .order_by('-total_marks', '-vote_count') \
        .first()

    if most_voted_suggestion:
        most_voted_suggestion['suggestions'] = suggestion_table.objects.get(pk=most_voted_suggestion['suggestions'])

    context = {
        'votes': votes,
        'most_voted_suggestion': most_voted_suggestion,
    }
    return render(request, 'admin/most_voted.html', context)


#GramApp progress total tables count view admin
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import (
    login_table, service_table, servicerequest_table, emergencynumber_table,
    notification_table, issues_table, panchayathcomplaint_table,
    suggestion_table, vote_table, file_upload_table, image_upload_table,
    user_table, panchayath_table, authority_table  # Import the new models
)
import logging

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)


@login_required(login_url='/')
def statistics_view(request):
    # 1. --- Initialize Counts ---
    counts = {
        'services_sent': 0,
        'emergency_numbers_sent': 0,
        'suggestions_sent': 0,
        'issues_received': 0,
        'complaints_received': 0,
        'service_requests_received': 0,
        'file_uploads': 0,
        'image_uploads': 0,
        'votes_received': 0,
        'notifications_sent': 0,
        'total_users': 0,          # Added
        'total_panchayaths': 0,   # Added
        'total_authorities': 0    # Added
    }

    # 2. --- Session and User Type Check (Still important for authorization) ---
    if not request.session.get('lid'):
        logger.warning("User not logged in or session key 'lid' is missing.")
        return redirect('/')  # Redirect to your login page

    try:
        user_login = login_table.objects.get(id=request.session['lid'])
        user_type = user_login.type
        logger.debug(f"User Type: {user_type}, Login ID: {request.session['lid']}")
    except login_table.DoesNotExist:
        logger.error(f"Login ID {request.session.get('lid')} not found in login_table.")
        return redirect('/')
    except Exception as e:
        logger.exception("An unexpected error occurred during user type check:")
        return HttpResponse("An unexpected error occurred.")

    # 3. --- Count Calculations (TOTAL Counts, NO Filtering) ---

    # Helper function (simplified - no filter needed)
    def get_total_count(model):
        try:
            query = model.objects.all()  # Use .all() for no filtering
            logger.debug(f"SQL Query ({model.__name__}): {query.query}")
            return query.count()
        except Exception as e:
            logger.exception(f"Error counting {model.__name__}:")
            return 0

    # Get total counts (no filtering by panchayath)
    counts['services_sent'] = get_total_count(service_table)
    counts['service_requests_received'] = get_total_count(servicerequest_table)
    counts['emergency_numbers_sent'] = get_total_count(emergencynumber_table)
    counts['suggestions_sent'] = get_total_count(suggestion_table)
    counts['issues_received'] = get_total_count(issues_table)
    counts['complaints_received'] = get_total_count(panchayathcomplaint_table)
    counts['file_uploads'] = get_total_count(file_upload_table)
    counts['image_uploads'] = get_total_count(image_upload_table)
    counts['votes_received'] = get_total_count(vote_table)
    counts['notifications_sent'] = get_total_count(notification_table)

    # Get total counts of users, panchayaths, and authorities
    counts['total_users'] = get_total_count(user_table)
    counts['total_panchayaths'] = get_total_count(panchayath_table)
    counts['total_authorities'] = get_total_count(authority_table)


    # 4. --- Render Template ---
    logger.debug(f"Final Counts: {counts}")
    return render(request, 'admin/statistics.html', {'counts': counts, 'user_type': user_type})

# ===========================================================================================
#                                            END ADMIN
# ===========================================================================================


"""
=====================================================================================================================
                                      HIGHAUTHORITY MODULE
=====================================================================================================================
"""



from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
import datetime


@login_required(login_url='/')
def h_profile(request):
    # Retrieve authority profile based on logged-in user's session ID
    a = authority_table.objects.get(LOGIN_id=request.session['lid'])
    # Render the profile view template with authority data
    return render(request, 'highaurthority/view profileh.html', {'authority': a})


@login_required(login_url='/')
def home(request):
    # Get current date and yesterday's date for comparison
    today = timezone.now().date()
    yesterday = today - datetime.timedelta(days=1)

    # Calculate service counts and percentage increase from yesterday
    service_count = service_table.objects.filter(date=today).count()
    yesterday_service_count = service_table.objects.filter(date=yesterday).count()
    service_increase_percentage = (
        round(((service_count - yesterday_service_count) / yesterday_service_count * 100), 2)
        if yesterday_service_count > 0 else 0
    )

    # Calculate service request counts and percentage increase from yesterday
    service_request_count = servicerequest_table.objects.filter(date=today).count()
    yesterday_request_count = servicerequest_table.objects.filter(date=yesterday).count()
    service_request_increase_percentage = (
        round(((service_request_count - yesterday_request_count) / yesterday_request_count * 100), 2)
        if yesterday_request_count > 0 else 0
    )

    # Get total counts of users, panchayaths, and authorities
    total_users = user_table.objects.count()
    total_panchayaths = panchayath_table.objects.count()
    total_authorities = authority_table.objects.count()

    # Prepare context dictionary for template rendering
    context = {
        'service_count': service_count,
        'service_request_count': service_request_count,
        'service_increase_percentage': service_increase_percentage,
        'service_request_increase_percentage': service_request_increase_percentage,
        'total_users': total_users,
        'total_panchayaths': total_panchayaths,
        'total_authorities': total_authorities,
    }
    # Render home page with statistics
    return render(request, 'highaurthority/index2.html', context)


@login_required(login_url='/')
def ratingpanchayath(request):
    # Fetch all panchayaths for rating
    a = panchayath_table.objects.all()
    # Render panchayath rating template
    return render(request, 'highaurthority/ratting panchayath.html', {'data': a})


@login_required(login_url='/')
def ratingpanchayath_post(request):
    # Process panchayath rating submission
    rating = request.POST['rating']
    feedback = request.POST['textfield1']
    TO = request.POST['select']

    # Create and save new rating object
    ob = rating_table()
    ob.rating = rating
    ob.feedback = feedback
    ob.FROM = login_table.objects.get(id=request.session['lid'])
    ob.TO = login_table.objects.get(id=TO)
    ob.type = 'authority'
    ob.date = datetime.datetime.today().date()
    ob.save()
    messages.success(request, 'Feedback sent successfully....')
    return redirect('/home')


@login_required(login_url='/')
def viewcomplaintsagainstpanchayath(request):
    # Get panchayaths under current high authority
    kk = panchayath_table.objects.filter(highauthority__LOGIN__id=request.session['lid'])
    # Fetch related complaints
    complaints = panchayathcomplaint_table.objects.filter(user__PANCHAYATH__in=kk)
    # Render complaints template
    return render(request, 'highaurthority/view complaint and send reoply to user.html', {'data': complaints})


@login_required(login_url='/')
def viewcomplaintsandsendreply(request):
    # Similar to above but for different reply view
    kk = panchayath_table.objects.filter(highauthority__LOGIN__id=request.session['lid'])
    complaints = panchayathcomplaint_table.objects.filter(user__PANCHAYATH__in=kk)
    return render(request, 'highaurthority/view complaint and send reply to panchayath.html', {'data': complaints})


@login_required(login_url='/')
def viewpanchayathandtakeaction(request, id):
    # Store complaint ID in session and show reply form
    request.session["comid"] = id
    return render(request, 'highaurthority/reply.html')


@login_required(login_url='/')
def sendreplytopanjayath(request, id):
    # Store complaint ID in session and show panchayath reply form
    request.session["coid"] = id
    return render(request, 'highaurthority/replytopanchayath.html')


@login_required(login_url='/')
def sendreplytopanchayathpost(request):
    # Process reply to panchayath
    reply = request.POST["reply"]
    ob = panchayathcomplaint_table.objects.get(id=request.session["comid"])
    ob.panchayathreply = reply
    ob.status = "reply to panchayath"
    ob.save()
    messages.success(request, 'reply Sended to panchayath....')
    return redirect('/home')


@login_required(login_url='/')
def sendreplypost(request):
    # Process reply to user
    reply = request.POST["reply"]
    ob = panchayathcomplaint_table.objects.get(id=request.session["comid"])
    ob.userreply = reply
    ob.status = "reply to user"
    ob.save()
    messages.success(request, 'reply Sended to user....')
    return redirect('/home')


def register(request):
    # Show registration form
    return render(request, 'highaurthority/register.html')


def addauthorityPost(request):
    # Process new authority registration
    # Create login credentials
    ob1 = login_table()
    ob1.usermame = request.POST["username"]
    ob1.password = request.POST["password"]
    ob1.type = 'highauthority'
    ob1.save()

    # Create authority profile
    ob = authority_table()
    ob.name = request.POST["name"]
    ob.place = request.POST["place"]
    ob.post = request.POST["post"]
    ob.pin = request.POST["pin"]
    ob.phone = request.POST["phone"]
    ob.email = request.POST["email"]
    ob.details = request.POST["details"]

    ob.LOGIN = ob1
    ob.save()
    messages.success(request, 'Registered successfully....')
    return redirect('/')


@login_required(login_url='/')
def highauthority_view_images(request):
    # Display all uploaded files/images
    a = file_upload_table.objects.all()
    return render(request, 'highaurthority/images.html', {'data': a})


@login_required(login_url='/')
def hchange_password(request):
    # Show change password form
    return render(request, 'highaurthority/change_password.html')


@login_required(login_url='/')
def hchange_passwordPOst(request):
    # Process password change request
    old = request.POST["previous_password"]
    newpwd = request.POST["new_password"]
    confmpwd = request.POST["confirm_password"]
    if newpwd == confmpwd:
        op = login_table.objects.filter(id=request.session["lid"], password=old)
        if op.exists():
            ob = login_table.objects.get(id=request.session["lid"], password=old)
            ob.password = newpwd
            ob.save()
            messages.success(request, 'Password changed successfully')
            return redirect('/home')
    messages.error(request, 'Password mismatch')
    return redirect('/hchange_password')


@login_required(login_url='/')
def viewpanchayath(request):
    # Display all panchayaths
    a = panchayath_table.objects.filter(highauthority__LOGIN_id=request.session['lid'])
    return render(request, 'highaurthority/admin view panchayath.html', {'data': a})


@login_required(login_url='/')
def addpanchayath(request):
    # Show add panchayath form with available areas
    ob = area_table.objects.all()
    return render(request, 'highaurthority/addpanchayath.html', {"val": ob})


def addPanchayathPost(request):
    # Process new panchayath addition
    # Create login credentials
    lo = login_table()
    lo.usermame = request.POST["textfield7"]
    lo.password = request.POST["textfield8"]
    lo.type = 'panchayath'
    lo.save()

    # Create panchayath profile
    ob = panchayath_table()
    ob.name = request.POST["textfield"]
    ob.LOGIN = lo
    ob.place = request.POST["textfield2"]
    ob.post = request.POST["textfield3"]
    ob.pin = request.POST["textfield4"]
    ob.phone = request.POST["textfield5"]
    ob.email = request.POST["textfield6"]
    ob.details = request.POST["textfield9"]
    ob.website = request.POST["website"]
    ob.AREA = area_table.objects.get(id=request.POST["select"])
    ob.highauthority = authority_table.objects.get(LOGIN_id=request.session['lid'])
    ob.save()
    messages.success(request, 'Registered...')
    return redirect('/viewpanchayath')


@login_required(login_url='/')
def delete_panchayath(request, lid):
    # Delete panchayath by login ID
    ob = login_table.objects.get(id=lid)
    ob.delete()
    messages.success(request, 'Deleted successfully....')
    return redirect('/viewpanchayath')


@login_required(login_url='/')
def edit_panchayath(request, lid):
    # Show edit form for selected panchayath
    request.session["panid"] = lid
    ob = panchayath_table.objects.get(id=lid)
    return render(request, 'highaurthority/editpanchayath.html', {'data': ob})


@login_required(login_url='/')
def editPanchayathPost(request):
    # Process panchayath edit submission
    ob = panchayath_table.objects.get(id=request.session["panid"])
    ob.name = request.POST["textfield"]
    ob.place = request.POST["textfield2"]
    ob.post = request.POST["textfield3"]
    ob.pin = request.POST["textfield4"]
    ob.phone = request.POST["textfield5"]
    ob.email = request.POST["textfield6"]
    ob.details = request.POST["textfield7"]
    ob.website = request.POST["website"]
    ob.save()
    messages.success(request, 'Edited successfully....')
    return redirect('/viewpanchayath')


@login_required(login_url='/')
def forward_issues(request):
    # Display forwarded issues
    ob = issues_table.objects.filter(reply='forwarded')
    return render(request, 'highaurthority/forwarded issues.html', {'data': ob})


@login_required(login_url='/')
def authority_most_voted_suggestions(request):
    # Get all votes ordered by date
    votes = vote_table.objects.all().order_by('-date')

    # Calculate most voted suggestion with total marks and vote count
    most_voted_suggestion = vote_table.objects.values('suggestions') \
        .annotate(total_marks=Sum('mark'), vote_count=Count('id')) \
        .order_by('-total_marks', '-vote_count') \
        .first()

    if most_voted_suggestion:
        most_voted_suggestion['suggestions'] = suggestion_table.objects.get(pk=most_voted_suggestion['suggestions'])

    context = {
        'votes': votes,
        'most_voted_suggestion': most_voted_suggestion,
    }
    return render(request, 'highaurthority/most_voted.html', context)


@login_required(login_url='/')
def viewandapprovesuggestions(request):
    # Display accepted suggestions
    ob = suggestion_table.objects.filter(status='accepted')
    return render(request, 'highaurthority/view & approved suggestions.html', {'data': ob})


#GramApp progress total tables count view HighAuthority
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import (
    login_table, service_table, servicerequest_table, emergencynumber_table,
    notification_table, issues_table, panchayathcomplaint_table,
    suggestion_table, vote_table, file_upload_table, image_upload_table,
    user_table, panchayath_table, authority_table  # Import the new models
)
import logging

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

@login_required(login_url='/')
def h_statistics_view(request):
    # 1. --- Initialize Counts ---
    counts = {
        'services_sent': 0,
        'emergency_numbers_sent': 0,
        'suggestions_sent': 0,
        'issues_received': 0,
        'complaints_received': 0,
        'service_requests_received': 0,
        'file_uploads': 0,
        'image_uploads': 0,
        'votes_received': 0,
        'notifications_sent': 0,
        'total_users': 0,  # Added
        'total_panchayaths': 0,  # Added
        'total_authorities': 0  # Added
    }

    # 2. --- Session and User Type Check (Still important for authorization) ---
    if not request.session.get('lid'):
        logger.warning("User not logged in or session key 'lid' is missing.")
        return redirect('/')  # Redirect to your login page

    try:
        user_login = login_table.objects.get(id=request.session['lid'])
        user_type = user_login.type
        logger.debug(f"User Type: {user_type}, Login ID: {request.session['lid']}")
    except login_table.DoesNotExist:
        logger.error(f"Login ID {request.session.get('lid')} not found in login_table.")
        return redirect('/')
    except Exception as e:
        logger.exception("An unexpected error occurred during user type check:")
        return HttpResponse("An unexpected error occurred.")

    # 3. --- Count Calculations (TOTAL Counts, NO Filtering) ---

    # Helper function (simplified - no filter needed)
    def get_total_count(model):
        try:
            query = model.objects.all()  # Use .all() for no filtering
            logger.debug(f"SQL Query ({model.__name__}): {query.query}")
            return query.count()
        except Exception as e:
            logger.exception(f"Error counting {model.__name__}:")
            return 0

    # Get total counts (no filtering by panchayath)
    counts['services_sent'] = get_total_count(service_table)
    counts['service_requests_received'] = get_total_count(servicerequest_table)
    counts['emergency_numbers_sent'] = get_total_count(emergencynumber_table)
    counts['suggestions_sent'] = get_total_count(suggestion_table)
    counts['issues_received'] = get_total_count(issues_table)
    counts['complaints_received'] = get_total_count(panchayathcomplaint_table)
    counts['file_uploads'] = get_total_count(file_upload_table)
    counts['image_uploads'] = get_total_count(image_upload_table)
    counts['votes_received'] = get_total_count(vote_table)
    counts['notifications_sent'] = get_total_count(notification_table)

    # Get total counts of users, panchayaths, and authorities
    counts['total_users'] = get_total_count(user_table)
    counts['total_panchayaths'] = get_total_count(panchayath_table)
    counts['total_authorities'] = get_total_count(authority_table)

    # 4. --- Render Template ---
    logger.debug(f"Final Counts: {counts}")
    return render(request, 'highaurthority/h_statistics.html', {'counts': counts, 'user_type': user_type})


# ===========================================================================================
#                                      END HIGHAUTHORITY
# ===========================================================================================



"""
=====================================================================================================================
                                      PANCHAYATH MODULE
=====================================================================================================================
"""


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
import datetime

@login_required(login_url='/')
def p_profile(request):
    # Retrieve panchayath profile based on logged-in user's session ID
    a = panchayath_table.objects.get(LOGIN_id=request.session['lid'])
    # Render profile view template
    return render(request, 'panchayath/view profile.html', {'panchayath': a})

@login_required(login_url='/')
def approvedservicerequest(request):
    # Show approved service requests for current panchayath
    a = servicerequest_table.objects.filter(SERVICE__PANCHAYATH__LOGIN_id=request.session["lid"], status='accepted')
    return render(request, 'panchayath/approved service request.html', {'data': a})

@login_required(login_url='/')
def manageservice(request):
    # Display all services for management
    a = service_table.objects.filter(PANCHAYATH__LOGIN_id=request.session['lid'])
    return render(request, 'panchayath/manage service.html', {'data': a})

@login_required(login_url='/')
def Panchayathhome(request):
    # Calculate dates for statistics
    today = timezone.now().date()
    yesterday = today - datetime.timedelta(days=1)

    # Calculate service statistics
    service_count = service_table.objects.filter(date=today).count()
    yesterday_service_count = service_table.objects.filter(date=yesterday).count()
    service_increase_percentage = (
        round(((service_count - yesterday_service_count) / yesterday_service_count * 100), 2)
        if yesterday_service_count > 0 else 0
    )

    # Calculate service request statistics
    service_request_count = servicerequest_table.objects.filter(date=today).count()
    yesterday_request_count = servicerequest_table.objects.filter(date=yesterday).count()
    service_request_increase_percentage = (
        round(((service_request_count - yesterday_request_count) / yesterday_request_count * 100), 2)
        if yesterday_request_count > 0 else 0
    )

    # Get total counts
    total_users = user_table.objects.count()
    total_panchayaths = panchayath_table.objects.count()
    total_authorities = authority_table.objects.count()

    # Prepare context for template
    context = {
        'service_count': service_count,
        'service_request_count': service_request_count,
        'service_increase_percentage': service_increase_percentage,
        'service_request_increase_percentage': service_request_increase_percentage,
        'total_users': total_users,
        'total_panchayaths': total_panchayaths,
        'total_authorities': total_authorities,
    }
    # Render panchayath home page
    return render(request, 'panchayath/index2.html', context)

@login_required(login_url='/')
def senddevelopmentdetails(request):
    # Show form to send development details
    ob = suggestion_table.objects.all()
    return render(request, 'panchayath/send development details.html')

@login_required(login_url='/')
def viewcomplaintsandforward(request):
    # Display complaints for forwarding
    ob = issues_table.objects.filter(USER__PANCHAYATH__LOGIN_id=request.session['lid'])
    return render(request, 'panchayath/view complaints and forward.html', {'data': ob})

@login_required(login_url='/')
def viewdevelopmentdetals(request):
    # Show development details view
    return render(request, 'panchayath/view development detals.html')

@login_required(login_url='/')
def viewservices(request):
    # Display all service requests
    ob = servicerequest_table.objects.all()
    return render(request, 'panchayath/view services.html', {'data': ob})

@login_required(login_url='/')
def prating(request):
    # Show ratings received by current panchayath
    a = rating_table.objects.filter(TO_id=request.session["lid"])
    return render(request, 'panchayath/prating.html', {'data': a})

@login_required(login_url='/')
def panchayath_view_images(request):
    # Display all uploaded files/images
    a = file_upload_table.objects.all()
    return render(request, 'panchayath/images.html', {'data': a})

@login_required(login_url='/')
def reply(request):
    # Show complaints for replying
    ob = panchayathcomplaint_table.objects.all()
    return render(request, 'highaurthority/reply.html', {'data': ob})

# Emergency Number Management
@login_required(login_url='/')
def pan_viewemergencynumber(request):
    # Show emergency numbers for current panchayath
    ob = emergencynumber_table.objects.filter(PANCHAYATH__LOGIN_id=request.session['lid'])
    return render(request, 'panchayath/viewemergencynumber.html', {'data': ob})

@login_required(login_url='/')
def addemergencynumbers(request):
    # Display form to add emergency numbers
    return render(request, 'panchayath/addemergencynumbers.html')

@login_required(login_url='/')
def edit_emergencynumbers(request, lid):
    # Show edit form for selected emergency number
    request.session["panid"] = lid
    ob = emergencynumber_table.objects.get(id=lid)
    return render(request, 'panchayath/editemergencynumber.html', {'data': ob})

@login_required(login_url='/')
def delete_emergencynumbers(request, lid):
    # Delete selected emergency number
    ob = emergencynumber_table.objects.get(id=lid)
    ob.delete()
    messages.success(request, 'Deleted successfully....')
    return redirect('/pan_viewemergencynumber')

@login_required(login_url='/')
def addemergencynumbersPost(request):
    # Process adding new emergency number
    ob = emergencynumber_table()
    ob.PANCHAYATH = panchayath_table.objects.get(LOGIN_id=request.session['lid'])
    ob.name = request.POST["textfield"]
    ob.number = request.POST["textfield2"]
    ob.details = request.POST["textfield3"]
    ob.save()
    messages.success(request, 'Added successfully....')
    return redirect('/pan_viewemergencynumber')

@login_required(login_url='/')
def editemergencynumbersPost(request):
    # Process editing existing emergency number
    ob = emergencynumber_table.objects.get(id=request.session["panid"])
    ob.name = request.POST["textfield"]
    ob.number = request.POST["textfield2"]
    ob.details = request.POST["textfield3"]
    ob.date = datetime.datetime.now()
    ob.save()
    messages.success(request, 'Edited successfully....')
    return redirect('/pan_viewemergencynumber')

# Service Management
@login_required(login_url='/')
def addservices(request):
    # Show form to add new service
    return render(request, 'panchayath/addservices.html')

@login_required(login_url='/')
def addservicesPost(request):
    # Process adding new service
    ob = service_table()
    ob.PANCHAYATH = panchayath_table.objects.get(LOGIN_id=request.session['lid'])
    ob.service = request.POST["textfield"]
    ob.details = request.POST["textfield2"]
    ob.date = datetime.datetime.now()
    ob.status = 'pending'
    ob.save()
    messages.success(request, 'Added successfully....')
    return redirect('/manageservice')

@login_required(login_url='/')
def edit_Service(request, id):
    # Show edit form for selected service
    request.session["panid"] = id
    ob = service_table.objects.get(id=id)
    return render(request, 'panchayath/editservice.html', {'data': ob})

@login_required(login_url='/')
def editservicesPost(request):
    # Process editing existing service
    ob = service_table.objects.get(id=request.session["panid"])
    ob.service = request.POST["textfield"]
    ob.details = request.POST["textfield2"]
    ob.date = datetime.datetime.now()
    ob.save()
    messages.success(request, 'Edited successfully....')
    return redirect('/manageservice')

@login_required(login_url='/')
def delete_Service(request, id):
    # Delete selected service
    ob = service_table.objects.get(id=id)
    ob.delete()
    messages.success(request, 'Deleted successfully....')
    return redirect('/manageservice')

# Complaint Handling
@login_required(login_url='/')
def reply_panchaythcomplaint(request, id):
    # Show reply form for complaint
    request.session["cid"] = id
    return render(request, 'panchayath/preply.html')

@login_required(login_url='/')
def viewcomplaintsandforwardpost(request):
    # Process complaint reply
    reply = request.POST["textarea"]
    ob = issues_table.objects.get(id=request.session["cid"])
    ob.reply = reply
    ob.save()
    messages.success(request, 'Reply Sended successfully....')
    return redirect('/viewcomplaintsandforward')

@login_required(login_url='/')
def forward(request, id):
    # Show forward complaint form
    request.session["cid"] = id
    a = issues_table.objects.get(id=id)
    p = authority_table.objects.all()
    return render(request, 'panchayath/forward.html', {'data': a, 'auth': p})

@login_required(login_url='/')
def defineforwardPOst(request):
    # Process complaint forwarding
    a = issues_table.objects.get(id=request.session["cid"])
    a.reply = 'forwarded'
    a.save()
    messages.success(request, 'Forwarded sucessfully....')
    return redirect('/viewcomplaintsandforward')

@login_required(login_url='/')
def panchayathaddsuggestionPOst(request):
    # Process adding new suggestion
    ob = suggestion_table()
    ob.details = request.POST['textfield']
    ob.PANCHAYATH = panchayath_table.objects.get(LOGIN_id=request.session['lid'])
    ob.status = 'pending'
    ob.save()
    messages.success(request, 'Sended successfully....')
    return redirect('/accept_reject_suggestions')

# Password Management
@login_required(login_url='/')
def pchange_password(request):
    # Show password change form
    return render(request, 'panchayath/change_password.html')

@login_required(login_url='/')
def pchange_passwordPOst(request):
    # Process password change
    old = request.POST["previous_password"]
    newpwd = request.POST["new_password"]
    confmpwd = request.POST["confirm_password"]
    if newpwd == confmpwd:
        op = login_table.objects.filter(id=request.session["lid"], password=old)
        if op.exists():
            ob = login_table.objects.get(id=request.session["lid"], password=old)
            ob.password = newpwd
            ob.save()
            messages.success(request, 'Password changed successfully')
            return redirect('/panchayathhome')
    messages.error(request, 'Password mismatch')
    return redirect('/pchange_password')

# Service Request Management
@login_required(login_url='/')
def accept_service_req(request, id):
    # Accept service request
    ob = servicerequest_table.objects.get(id=id)
    ob.status = 'accepted'
    ob.save()
    messages.success(request, 'Accepted successfully....')
    return redirect('/viewservices')

@login_required(login_url='/')
def reject_service_req(request, id):
    # Reject service request
    ob = servicerequest_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    messages.success(request, 'Rejected successfully....')
    return redirect('/viewservices')

@login_required(login_url='/')
def about_us(request):
    # Show about us page
    return render(request, 'panchayath/about_us.html')

@login_required(login_url='/')
def pan_recive_reply_from_authority(request):
    # Show replies received from authority
    ob = panchayathcomplaint_table.objects.filter(user__PANCHAYATH__LOGIN_id=request.session['lid'],status='reply to panchayath')
    return render(request, 'panchayath/reply_from_authority.html', {'data': ob})

from django.core.files.storage import FileSystemStorage
from django.db.models import Sum, Count

# Image Feed Management
@login_required(login_url='/')
def image_feed(request):
    # Show image feed page
    return render(request, 'panchayath/image_feed.html')

@login_required(login_url='/')
def delete_image_feed(request, id):
    # Delete image from feed
    image = image_upload_table.objects.get(id=id)
    image.delete()
    messages.success(request, 'Deleted successfully....')
    return redirect('/view_image_feed')

@login_required(login_url='/')
def view_image_feed(request):
    # Display all images in feed
    ob = image_upload_table.objects.filter(PANCHAYATH__LOGIN_id=request.session['lid'])
    return render(request, 'panchayath/image_feed.html', {'data': ob})

@login_required(login_url='/')
def adddimagefeedPost(request):
    # Process adding new image to feed
    img = request.FILES["image"]
    fs = FileSystemStorage()
    fsave = fs.save(img.name, img)
    ob = image_upload_table()
    ob.image = fsave
    ob.PANCHAYATH = panchayath_table.objects.get(LOGIN=request.session["lid"])
    ob.date = datetime.datetime.now().date()
    ob.save()
    messages.success(request, 'Added successfully....')
    return redirect('/view_image_feed')

# Suggestion Management
@login_required(login_url='/')
def accept_reject_suggestions(request):
    # Show all suggestions for approval
    ob = suggestion_table.objects.filter(PANCHAYATH__LOGIN_id=request.session['lid'])
    return render(request, 'panchayath/accept_reject_suggestions.html', {'data': ob})

@login_required(login_url='/')
def accept_suggestion(request, id):
    # Accept suggestion
    ob = suggestion_table.objects.get(id=id)
    ob.status = 'accepted'
    ob.save()
    messages.success(request, 'Accepted successfully ....')
    return redirect('/accept_reject_suggestions')

@login_required(login_url='/')
def reject_suggestion(request, id):
    # Reject suggestion
    ob = suggestion_table.objects.get(id=id)
    ob.status = 'rejected'
    ob.save()
    messages.success(request, 'Rejected successfully....')
    return redirect('/accept_reject_suggestions')

@login_required(login_url='/')
def delete_suggestion(request, lid):
    # Delete suggestion
    ob = suggestion_table.objects.get(id=lid)
    ob.delete()
    messages.success(request, 'Deleted successfully....')
    return redirect('/accept_reject_suggestions')

@login_required(login_url='/')
def most_voted_suggestions(request):
    # Show most voted suggestions
    votes = vote_table.objects.all().order_by('-date')
    most_voted_suggestion = vote_table.objects.values('suggestions') \
        .annotate(total_marks=Sum('mark'), vote_count=Count('id')) \
        .order_by('-total_marks', '-vote_count') \
        .first()
    if most_voted_suggestion:
        most_voted_suggestion['suggestions'] = suggestion_table.objects.get(pk=most_voted_suggestion['suggestions'])
    context = {
        'votes': votes,
        'most_voted_suggestion': most_voted_suggestion,
    }
    return render(request, 'panchayath/most_voted.html', context)

@login_required(login_url='/')
def pviewandapprovesuggestions(request):
    # Show approved suggestions
    ob = suggestion_table.objects.filter(status='accepted')
    return render(request, 'panchayath/view & approved suggestions.html', {'data': ob})

# Notification Management
@login_required(login_url='/')
def sendnotification(request):
    # Show notification form
    ob = notification_table.objects.all()
    return render(request, 'panchayath/send notification.html')

@login_required(login_url='/')
def send_notificationsPost(request):
    # Process sending new notification
    ob = notification_table()
    ob.PANCHAYATH = panchayath_table.objects.get(LOGIN_id=request.session["lid"])
    ob.notification = request.POST["textarea"]
    ob.type = request.POST["select"]
    ob.date = datetime.datetime.now()
    ob.save()
    messages.success(request, 'Sended successfully....')
    return redirect('/pan_view_notifications')

@login_required(login_url='/')
def pan_view_notifications(request):
    # Display notifications for current panchayath
    ob = notification_table.objects.filter(PANCHAYATH__LOGIN_id=request.session['lid'])
    return render(request, 'panchayath/manage_notifications.html', {'data': ob})

@login_required(login_url='/')
def edit_notifications(request, lid):
    # Show edit form for notification
    request.session["panid"] = lid
    ob = notification_table.objects.get(id=lid)
    return render(request, 'panchayath/edit_notifiactions.html', {'data': ob})

@login_required(login_url='/')
def delete_notifications(request, lid):
    # Delete notification
    ob = notification_table.objects.get(id=lid)
    ob.delete()
    messages.success(request, 'Deleted successfully....')
    return redirect('/pan_view_notifications')

@login_required(login_url='/')
def edit_notification_Post(request):
    # Process editing notification
    ob = notification_table.objects.get(id=request.session["panid"])
    ob.notification = request.POST["notification"]
    ob.type = request.POST["type"]
    ob.date = datetime.datetime.now()
    ob.save()
    messages.success(request, 'Edited successfully....')
    return redirect('/pan_view_notifications')


# GramApp progress total tables count view panchayath
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import (
    login_table, service_table, servicerequest_table, emergencynumber_table,
    notification_table, issues_table, panchayathcomplaint_table,
    suggestion_table, vote_table, file_upload_table, image_upload_table,
    user_table, panchayath_table, authority_table  # Import the new models
)
import logging

# Set up logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler()
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)

@login_required(login_url='/')
def p_statistics_view(request):
    # 1. --- Initialize Counts ---
    counts = {
        'services_sent': 0,
        'emergency_numbers_sent': 0,
        'suggestions_sent': 0,
        'issues_received': 0,
        'complaints_received': 0,
        'service_requests_received': 0,
        'file_uploads': 0,
        'image_uploads': 0,
        'votes_received': 0,
        'notifications_sent': 0,
        'total_users': 0,  # Added
        'total_panchayaths': 0,  # Added
        'total_authorities': 0  # Added
    }

    # 2. --- Session and User Type Check (Still important for authorization) ---
    if not request.session.get('lid'):
        logger.warning("User not logged in or session key 'lid' is missing.")
        return redirect('/')  # Redirect to your login page

    try:
        user_login = login_table.objects.get(id=request.session['lid'])
        user_type = user_login.type
        logger.debug(f"User Type: {user_type}, Login ID: {request.session['lid']}")
    except login_table.DoesNotExist:
        logger.error(f"Login ID {request.session.get('lid')} not found in login_table.")
        return redirect('/')
    except Exception as e:
        logger.exception("An unexpected error occurred during user type check:")
        return HttpResponse("An unexpected error occurred.")

    # 3. --- Count Calculations (TOTAL Counts, NO Filtering) ---

    # Helper function (simplified - no filter needed)
    def get_total_count(model):
        try:
            query = model.objects.all()  # Use .all() for no filtering
            logger.debug(f"SQL Query ({model.__name__}): {query.query}")
            return query.count()
        except Exception as e:
            logger.exception(f"Error counting {model.__name__}:")
            return 0

    # Get total counts (no filtering by panchayath)
    counts['services_sent'] = get_total_count(service_table)
    counts['service_requests_received'] = get_total_count(servicerequest_table)
    counts['emergency_numbers_sent'] = get_total_count(emergencynumber_table)
    counts['suggestions_sent'] = get_total_count(suggestion_table)
    counts['issues_received'] = get_total_count(issues_table)
    counts['complaints_received'] = get_total_count(panchayathcomplaint_table)
    counts['file_uploads'] = get_total_count(file_upload_table)
    counts['image_uploads'] = get_total_count(image_upload_table)
    counts['votes_received'] = get_total_count(vote_table)
    counts['notifications_sent'] = get_total_count(notification_table)

    # Get total counts of users, panchayaths, and authorities
    counts['total_users'] = get_total_count(user_table)
    counts['total_panchayaths'] = get_total_count(panchayath_table)
    counts['total_authorities'] = get_total_count(authority_table)

    # 4. --- Render Template ---
    logger.debug(f"Final Counts: {counts}")
    return render(request, 'panchayath/p_statistics.html', {'counts': counts, 'user_type': user_type})


# ===========================================================================================
#                                            END PANCHAYATH
# ===========================================================================================




"""
=====================================================================================================================
                                     USER APP MODULE
=====================================================================================================================
"""

def view_pachayath(request):
    lid = request.POST['lid']
    i = user_table.objects.get(LOGIN=lid)
    profile = [{
        'id':i.id,
        'name':i.name,
        'place':i.place,
        'post':i.post,
        'pin':i.pin,
        'phone':i.phone,
        'email':i.email,
        'PANCHAYATH':i.PANCHAYATH.name,
    }]
    return JsonResponse({'status':'ok','data':profile})

# view panchayath
def view_panchayath(request):
    ob = panchayath_table.objects.all()
    print(ob, "adage")
    mdata = []
    for i in ob:
        data = { 'PANCHAYATH': i.name,
                 'id': i.id,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

#user register
def user_register(request):
    print(request.POST,"uuuki")
    name=request.POST['name']
    place=request.POST['place']
    pin=request.POST['pin']
    post=request.POST['post']
    phone=request.POST['phone']
    email=request.POST['email']
    image = request.FILES['image']
    fs=FileSystemStorage()
    fn=fs.save(image.name,image)
    PANCHAYATH=request.POST['PANCHAYATH']
    uname=request.POST['uname']
    password=request.POST['password']

    lob1=login_table()
    lob1.usermame = uname
    lob1.password = password
    lob1.type = 'user'
    lob1.save()
    lob=user_table()
    lob.name = name
    lob.PANCHAYATH = panchayath_table.objects.get(id=PANCHAYATH)
    lob.place = place
    lob.post = post
    lob.pin = pin
    lob.phone = phone
    lob.email = email
    lob.image = fn
    lob.LOGIN =lob1
    lob.save()
    print("uuuuuuuuu",lob)
    return JsonResponse({'task':'valid'})

#view profile
def em_view_profile(request):
    lid = request.POST.get('lid')  # Use .get() to avoid KeyError
    if not lid:
        return JsonResponse({"status": "error", "message": "Missing 'lid' parameter"}, status=400)

    try:
        ob = user_table.objects.get(LOGIN_id=lid)  # Get the first object or None
        if ob:
            return JsonResponse({
                "status": "ok",
                'name': ob.name,
                'image': request.build_absolute_uri(ob.image.url) if ob.image else None,
                'place': ob.place,
                'post': ob.post,
                'pin': str(ob.pin),
                'phone': str(ob.phone),
                'email': ob.email,
                'PANCHAYATH': ob.PANCHAYATH.name,
            })
        else:
            return JsonResponse({"status": "error", "message": "User not found"}, status=404)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)



#login
def andlogin(request):
    print(request.POST)
    un = request.POST['username']
    pwd = request.POST['password']
    print(un, pwd)
    try:
        ob = login_table.objects.get(usermame=un, password=pwd)

        if ob is None:
            data = {"task": "invalid"}
        else:
            print("in user function")
            data = {"task": "valid", "lid": ob.id,"type":ob.type}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)
    except:
        data = {"task": "invalid"}
        r = json.dumps(data)
        print(r)
        return HttpResponse(r)

#service
def user_view_service(request):
    ob=service_table.objects.exclude(status='rejected')
    print(ob,"qwertyuio")
    mdata=[]
    for i in ob:
        data={'service':i.service,
              'PANCHAYATH':i.PANCHAYATH.name,
              'date':str(i.date),
              "details":i.details,
              'id':i.id,
              'statuss':i.status}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status":"ok","data":mdata})

def service_request(request):
    if request.method == 'POST':
        try:
            service_text = request.POST['service']
            lid = request.POST['lid']
            sid = request.POST['sid']

            lob = servicerequest_table()
            lob.USER = user_table.objects.get(LOGIN__id=lid)
            lob.SERVICE = service_table.objects.get(id=sid)
            lob.request = service_text
            lob.status = "pending"
            lob.date = datetime.datetime.today()
            lob.save()

            return JsonResponse({'task': 'ok'})
        except Exception as e:
            return JsonResponse({'task': 'error', 'message': str(e)})
    else:
        return JsonResponse({'task': 'error', 'message': 'Invalid request method'})

#complaint against the panchayath
def view_panchayath_complaint(request):
    lid=request.POST['lid']
    ob=panchayathcomplaint_table.objects.filter(user__LOGIN_id=lid).order_by('-id')
    print(ob,"hh")
    mdata=[]
    for i in ob:
        data={'complaint':i.complaint,'date':str(i.date),"preply":i.panchayathreply,"ureply":i.userreply,'id':i.id,'statuss':i.status}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status":"ok","data":mdata})

def send_complaint(request):
    comp = request.POST['complaint']
    lid = request.POST['lid']
    lob = panchayathcomplaint_table()
    lob.user = user_table.objects.get(LOGIN_id=lid)
    lob.complaint = comp
    lob.userreply = "pending"
    lob.panchayathreply = "pending"
    lob.date = datetime.datetime.today()
    lob.save()
    return JsonResponse({'task': 'ok'})

def user_delete_complaint(request):
    complaint_id = request.POST['id']
    ob = panchayathcomplaint_table.objects.get(id=complaint_id)
    ob.delete()
    return JsonResponse({'status': 'ok', 'message': 'complaint deleted successfully'})

#send issues to panchayath
def view_issues(request):
    lid=request.POST['lid']
    ob=issues_table.objects.filter(USER__LOGIN_id=lid).order_by('-id')
    print(ob,"adage")
    mdata=[]
    for i in ob:
        data={
              "complaint":i.complaint, 'id':i.id,
        'date':str(i.date),'reply':i.reply}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status":"ok","data":mdata})

def send_issues(request):
    lid = request.POST['lid']
    request = request.POST['complaint']
    lob = issues_table()
    lob.USER = user_table.objects.get(LOGIN__id=lid)
    lob.complaint = request
    lob.reply = "pending"
    lob.date = datetime.datetime.today()
    lob.save()
    return JsonResponse({'status': 'ok'})

#user delete their issues
def user_delete_issues(request):
    issues_id = request.POST['id']
    ob = issues_table.objects.get(id=issues_id)
    ob.delete()
    return JsonResponse({'status': 'ok', 'message': 'issues deleted successfully'})

#vote for suggestions
def view_vote_suggetions(request):
    ob=suggestion_table.objects.all()
    print(ob,"adage")
    mdata=[]
    for i in ob:
        data={'PANCHAYATH':i.PANCHAYATH.name,
              "status":i.status,
              'id':i.id,
              'details':i.details}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status":"ok","data":mdata})

#view emergencynumber
# def view_emergencynumber(request):
#     ob1=user_table.objects.get(LOGIN=lid)
#     plid=ob1.PANCHAYATH.LOGIN.id
#     ob = emergencynumber_table.objects.filter(PANCHAYATH__LOGIN_id=plid)
#     print(ob, "adage")
#     mdata = []
#     for i in ob:
#         data = {'name': i.name,
#                 'PANCHAYATH': i.PANCHAYATH.name,
#                 "number": i.number,
#                 'id': i.id,
#                 'details': i.details}
#         mdata.append(data)
#         print(mdata)
#     return JsonResponse({"status": "ok", "data": mdata})

from django.http import JsonResponse
from .models import user_table, emergencynumber_table  # Adjust imports as needed


def view_emergencynumber(request):
    # Get lid from query parameters
    lid = request.GET.get('lid')
    if not lid:
        return JsonResponse({"status": "error", "message": "Login ID (lid) is required"}, status=400)

    # Fetch user and related panchayath data
    try:
        ob1 = user_table.objects.get(LOGIN_id=lid)  # Use LOGIN_id to reference the foreign key
        plid = ob1.PANCHAYATH.LOGIN.id
        ob = emergencynumber_table.objects.filter(PANCHAYATH__LOGIN_id=plid)

        mdata = []
        for i in ob:
            data = {
                'name': i.name,
                'PANCHAYATH': i.PANCHAYATH.name,
                "number": i.number,
                'id': i.id,
                'details': i.details
            }
            mdata.append(data)

        return JsonResponse({"status": "ok", "data": mdata})

    except user_table.DoesNotExist:
        return JsonResponse({"status": "error", "message": "User not found"}, status=404)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)

#view notifications
def view_notification(request):
    lid=request.POST['lid']

    ob1=user_table.objects.get(LOGIN=lid)
    plid=ob1.PANCHAYATH.LOGIN.id
    ob = notification_table.objects.filter(PANCHAYATH__LOGIN_id=plid)
    print(ob, "adage")
    mdata = []
    for i in ob:
        data = {
            'notification': i.notification,
            'PANCHAYATH': i.PANCHAYATH.name,
            'date': i.date.strftime("%Y-%m-%d"),  # Format the date here!
            "type": i.type,
            'id': i.id,
        }
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

#request status
def request_status(request):
    lid=request.POST['lid']

    ob = servicerequest_table.objects.filter(USER__LOGIN_id=lid)
    print(ob, "adage")
    mdata = []
    for i in ob:
        data = {'request': i.request,
                "status": i.status,
                'id': i.id,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

# user rated to panchayath
def view_rating(request):
    lid=request.POST['lid']
    ob1=user_table.objects.get(LOGIN=lid)
    plid=ob1.PANCHAYATH.LOGIN.id
    ob = rating_table.objects.filter(TO=plid, type='user')
    mdata = []
    for i in ob:
        data = {'rating': str(i.rating),
                'feedback': i.feedback,
                'from': i.FROM.usermame,
                "type": i.type,
                'id': i.id,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

# def send_rating(request):
#     print(request.POST,"hhhhhhhhhhhhhh")
#     rating = request.POST['rating']
#     feedback = request.POST['feedback']
#     lid = request.POST['lid']
#     lob = rating_table()
#     lob.FROM = login_table.objects.get(id=lid)
#     kk= user_table.objects.get(LOGIN__id=lid)
#     ll=kk.PANCHAYATH.id
#     lob.TO = login_table.objects.get(id=ll)
#     lob.rating = rating
#     lob.feedback = feedback
#     lob.type = 'user to panchayath'
#     lob.date = datetime.datetime.today()
#     lob.save()
#     return JsonResponse({'task': 'ok'})


def send_rating(request):
    print(request.POST, "hhhhhhhhhhhhhh")
    rating = request.POST['rating']
    feedback = request.POST['feedback']
    lid = request.POST['lid']

    lob = rating_table()
    lob.FROM = login_table.objects.get(id=lid)  # User submitting the rating
    kk = user_table.objects.get(LOGIN__id=lid)  # Get user details
    panchayath = kk.PANCHAYATH  # Get the panchayath object
    ll = panchayath.LOGIN.id  # Get the login_table ID associated with the panchayath

    lob.TO = login_table.objects.get(id=ll)  # Set the TO field to the panchayath's login
    lob.rating = rating
    lob.feedback = feedback
    lob.type = 'user to panchayath'
    lob.date = datetime.datetime.today()
    lob.save()

    return JsonResponse({'task': 'ok'})

#viewd authority rated the panchayath
def h_view_rating(request):
    lid=request.POST['lid']
    ob1=user_table.objects.get(LOGIN_id=lid)
    plid=ob1.PANCHAYATH.LOGIN.id
    ob = rating_table.objects.filter(TO=plid, type='authority')
    mdata = []
    for i in ob:
        data = {'rating': str(i.rating),
                'feedback': i.feedback,
                'from': i.FROM.usermame,
                "type": i.type,
                'id': i.id,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

#total rating by users
def user_view_rating(request):

    ob = rating_table.objects.filter(FROM__type='user')
    print(ob,"jjjj")
    mdata = []
    for i in ob:
        data = {'rating': str(i.rating),
                'feedback': i.feedback,
                'from': i.FROM.usermame,
                "type": i.type,
                'id': i.id,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

#own rating
def own_view_rating(request):
    lid=request.POST['lid']
    ob = rating_table.objects.filter(FROM__id=lid)
    print(ob,"jjjjjjj")
    mdata = []
    for i in ob:
        data = {'rating': str(i.rating),
                'feedback': i.feedback,
                "type": i.type,
                'id': i.id,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

#user delete their ratings
def user_delete_rating(request):
    if request.method == 'POST':
      rating_id = request.POST.get('id')
      if not rating_id:
        return JsonResponse({'status': 'error', 'message': 'Missing rating ID'}, status=400)

      try:
          ob = rating_table.objects.get(id=rating_id)
          ob.delete()
          return JsonResponse({'status': 'ok', 'message': 'Rating deleted successfully'})
      except rating_table.DoesNotExist:
          return JsonResponse({'status': 'error', 'message': 'Rating not found'}, status=404)
      except Exception as e:
          return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    else:
      return JsonResponse({'status': 'error', 'message': 'Invalid request Method'},status=405)

# image view and upload
from django.http import JsonResponse
from .models import file_upload_table, user_table
import datetime
from django.core.exceptions import ObjectDoesNotExist
import imghdr
from django.views.decorators.csrf import csrf_exempt

# Send Image Upload
@csrf_exempt
def send_file_upload(request):
    if request.method != "POST":
        return JsonResponse({"status": "error", "message": "Invalid request method"}, status=405)

    lid = request.POST.get('lid')
    image = request.FILES.get('image')
    name = request.POST.get('name', '').strip()
    number = request.POST.get('number', '').strip()
    details = request.POST.get('details', '').strip()

    if not lid:
        return JsonResponse({"status": "error", "message": "Login ID is required"}, status=400)
    if not name:
        return JsonResponse({"status": "error", "message": "Name is required"}, status=400)
    if not number:
        return JsonResponse({"status": "error", "message": "Number is required"}, status=400)
    if not details:
        return JsonResponse({"status": "error", "message": "Details are required"}, status=400)
    if not image:
        return JsonResponse({"status": "error", "message": "Image is required"}, status=400)

    if image:
        image_type = imghdr.what(image)
        if image_type not in ['jpeg', 'png', 'jpg']:
            return JsonResponse(
                {"status": "error", "message": "Invalid file type. Only JPEG, PNG, and JPG are allowed."},
                status=400)

    try:
        user = user_table.objects.get(LOGIN__id=lid)
    except ObjectDoesNotExist:
        return JsonResponse({"status": "error", "message": "User not found"}, status=404)

    lob = file_upload_table(
        USER=user,
        image=image,
        name=name,
        number=number,
        details=details,
        date=datetime.date.today(),
    )
    lob.save()

    return JsonResponse({'status': 'ok', 'message': 'File uploaded successfully'})

def whole_view_file_upload(request):
    lid = request.POST['lid']
    ob = file_upload_table.objects.all()
    print(ob, "adghage")
    mdata = []
    for i in ob:
        data = {
            "image": request.build_absolute_uri(i.image.url),
            'USER': i.USER.name,
            'date': str(i.date),
            'name': i.name,
            'details': i.details,
        }
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

#own file uploads and delete
def view_file_upload(request):
    lid = request.POST['lid']
    ob = file_upload_table.objects.filter(USER__LOGIN_id=lid).order_by('-id')
    print(ob, "adage")
    mdata = []
    for i in ob:
        data = {
            "image": request.build_absolute_uri(i.image.url), 'id': i.id,
            'date': str(i.date),
            'name': i.name,
            'details': i.details,}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

def user_delete_uploads(request):
    image_id = request.POST['id']
    ob = file_upload_table.objects.get(id=image_id)
    ob.delete()
    return JsonResponse({'status': 'ok', 'message': 'image deleted successfully'})

def edit_profile(request):
    try:
        lid = request.POST.get('lid')
        name = request.POST.get('name')
        place = request.POST.get('place')
        pin = request.POST.get('pin')
        post = request.POST.get('post')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        panchayath_id = request.POST.get('panchayath')
        image = request.FILES.get('image')

        if not lid or not panchayath_id:
            return JsonResponse({'status': 'error', 'message': 'Missing required fields'}, status=400)

        lob = user_table.objects.get(LOGIN_id=lid)

        lob.name = name
        lob.place = place
        lob.post = post
        lob.pin = pin
        lob.phone = phone
        lob.email = email
        lob.PANCHAYATH = panchayath_table.objects.get(id=panchayath_id)

        if image:
            fs = FileSystemStorage()
            fn = fs.save(image.name, image)
            lob.image = fn

        lob.save()
        return JsonResponse({'status': 'ok'})
    except user_table.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'User not found'}, status=404)
    except panchayath_table.DoesNotExist:
        return JsonResponse({'status': 'error', 'message': 'Panchayath not found'}, status=404)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)


# def user_view_feed_image(request):
#     ob = image_upload_table.objects.all()
#     print(ob, "adghhgage")
#     mdata = []
#     for i in ob:
#         data = {
#             'image': i.image.url,
#             'PANCHAYATH': i.PANCHAYATH.name}
#         mdata.append(data)
#     print(mdata)
#     return JsonResponse({"status": "ok", "data": mdata})

from django.http import JsonResponse
from django.utils.datastructures import MultiValueDictKeyError

def user_view_feed_image(request):
    try:
        # Try to get 'lid' from POST first, then fall back to GET
        lid = request.POST.get('lid') or request.GET.get('lid')
        if not lid:
            return JsonResponse({"status": "error", "message": "Missing 'lid' parameter"}, status=400)

        user = user_table.objects.get(LOGIN_id=lid)
        pan = user.PANCHAYATH.id
        ob = image_upload_table.objects.filter(PANCHAYATH_id=pan)  # Use filter instead of all
        mdata = []
        for i in ob:
            data = {
                'image': i.image.url,
                'PANCHAYATH': i.PANCHAYATH.name
            }
            mdata.append(data)
        return JsonResponse({"status": "ok", "data": mdata})
    except MultiValueDictKeyError:
        return JsonResponse({"status": "error", "message": "Missing 'lid' parameter"}, status=400)
    except user_table.DoesNotExist:
        return JsonResponse({"status": "error", "message": "User not found"}, status=404)
    except Exception as e:
        return JsonResponse({"status": "error", "message": str(e)}, status=500)


def submit_vote(request):
    print(request.POST)
    sid = request.POST['sid']
    lid = request.POST['lid']

    a=vote_table()
    a.suggestions=suggestion_table.objects.get(id=sid)
    a.user=user_table.objects.get(LOGIN_id=lid)
    a.date=datetime.datetime.now().today()
    a.save()
    return JsonResponse({'task': 'ok'})

def user_view_vote_result(request):
    lid = request.POST['lid']
    ob = vote_table.objects.all()
    print(ob, "adghhgage")
    mdata = []
    for i in ob:
        data = {
            'suggestions': i.suggestions.details,
            'mark': i.mark,
            'date': str(i.date),
            'user': i.user.name}
        mdata.append(data)
        print(mdata)
    return JsonResponse({"status": "ok", "data": mdata})

def submit_data(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            lid = data.get("lid")
            selected_id = data.get("selectedId")

            if not lid or not selected_id:
                return JsonResponse({"error": "Missing lid or selectedId"}, status=400)

            vote_table.objects.create(user=user_table.objects.get(LOGIN__id=lid), suggestions=selected_id)

            return JsonResponse({"message": "Data inserted successfully", "lid": lid, "selectedId": selected_id}, status=201)

        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

    return JsonResponse({"error": "Invalid request method"}, status=405)


def submit_votes(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            print("Received Data:", data)

            votes = data.get('votes', [])

            if not votes:
                return JsonResponse({'task': 'error', 'message': 'No votes received'}, status=400)

            for vote in votes:
                suggestion_id = vote.get('sid')
                user_id = vote.get('lid')
                interested = vote.get('interested')

                print(f"Processing Vote -> SID: {suggestion_id}, UID: {user_id}, Interested: {interested}")

                if suggestion_id and user_id:
                    suggestion_obj = suggestion_table.objects.get(id=suggestion_id)
                    user_obj = user_table.objects.get(LOGIN__id=user_id)

                    new_vote = vote_table(
                        suggestions=suggestion_obj,
                        user=user_obj,
                        mark=interested,
                        date=datetime.datetime.today()
                    )
                    new_vote.save()

            return JsonResponse({'task': 'ok'})

        except Exception as e:
            print("Error:", str(e))
            return JsonResponse({'task': 'error', 'message': str(e)}, status=400)

    return JsonResponse({'task': 'invalid_request'}, status=405)


# ===========================================================================================
#                                            END USER APP
# ===========================================================================================



@login_required(login_url='/')
def admin_add_area(request):
    return render(request, 'admin/admin_add_area.html')

@login_required(login_url='/')
def admin_add_areaPost(request):
    ob = area_table()
    # ob.PANCHAYATH = panchayath_table.objects.get(LOGIN_id=request.session['lid'])
    ob.name = request.POST["area_name"]
    ob.details = request.POST["details"]
    ob.save()
    messages.success(request, 'Added successfully....')
    return redirect('/admin_add_area')


