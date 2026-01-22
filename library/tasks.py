from celery import shared_task
from .models import Loan
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone

@shared_task
def send_loan_notification(loan_id):
    try:
        loan = Loan.objects.get(id=loan_id)
        member_email = loan.member.user.email
        book_title = loan.book.title
        send_mail(
            subject='Book Loaned Successfully',
            message=f'Hello {loan.member.user.username},\n\nYou have successfully loaned "{book_title}".\nPlease return it by the due date.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[member_email],
            fail_silently=False,
        )
    except Loan.DoesNotExist:
        pass

@shared_task
def check_overdue_loans():
    """ Check for overdue loans and send notifications to members daily"""
    today = timezone.now().date()
    
    # Find all active loans that are overdue(due_date has passed)
    overdue_loans = Loan.objects.select_related("book","book_author", "member__user").filter(
        is_returned= False,
        due_date__lt=today
    )
    
    processed_count = 0
    
    for loan in overdue_loans:
        try:
            # validate email exists or not
            member_email = loan.member.user.email
            if not member_email:
                # Add a logger here for tracking or debugging
                continue
            book_title = loan.book.title
            days_overdue = (today - loan.due_date).days
            
            send_mail(
                subject='Overdue Book Return Reminder',
                message=f'Hello {loan.member.user.username}, \n\n'
                        f' This is a reminder that a book "{book_title}"you borrowed on {loan.loan_date} \n\n'
                        f'(due date: {loan.due_date}) is now {days_overdue} days overdue.\n\n'
                        f'Please return it as soon as possible.\n\n',
                from_email = settings.DEFAULT_FROM_EMAIL,
                receipent_list=[member_email],
                fail_silently=False,
                
            )
            processed_count += 1
        except Exception as e:
            # Add a logger here
            pass