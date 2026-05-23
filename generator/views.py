import random
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Round, Ticket

@login_required(login_url='/lotto/login/') # 로그인 안 한 사용자는 로그인 페이지로 이동
def buy_ticket(request):
    user = request.user # 현재 로그인된 실제 유저 세션 획득
    
    current_round = Round.objects.last()
    if not current_round:
        current_round = Round.objects.create(id=1)

    if request.method == 'POST':
        is_automatic = request.POST.get('is_automatic') == 'true'
        
        # 회차 마감 검증
        if current_round.winning_numbers:
            return redirect('buy_ticket')

        if is_automatic:
            numbers_list = sorted(random.sample(range(1, 46), 6))
            numbers_str = ",".join(map(str, numbers_list))
        else:
            numbers_str = request.POST.get('manual_numbers', '')

        Ticket.objects.create(
            user=user, # 로그인된 유저 바인딩
            round=current_round,
            numbers=numbers_str,
            is_automatic=is_automatic
        )
        return redirect('buy_ticket')

    my_tickets = Ticket.objects.filter(user=user)
    return render(request, 'generator/buy.html', {
        'my_tickets': my_tickets, 
        'current_round': current_round,
        'current_user': user
    })

def admin_draw(request):
    current_round = Round.objects.last()
    if not current_round:
        current_round = Round.objects.create(id=1)

    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'draw' and not current_round.winning_numbers:
            winning_list = sorted(random.sample(range(1, 46), 6))
            winning_str = ",".join(map(str, winning_list))
            current_round.winning_numbers = winning_str
            current_round.save()

            winning_set = set(winning_list)
            tickets = Ticket.objects.filter(round=current_round)

            for ticket in tickets:
                ticket_set = set(map(int, ticket.numbers.split(',')))
                match_count = len(winning_set & ticket_set)

                if match_count == 6:   rank_result = '1등'
                elif match_count == 4: rank_result = '4등'
                elif match_count == 3: rank_result = '5등'
                else:                  rank_result = '낙첨'

                ticket.rank = rank_result
                ticket.save()
        
        elif action == 'next_round' and current_round.winning_numbers:
            Round.objects.create(id=current_round.id + 1)
        
        return redirect('admin_draw')

    all_tickets = Ticket.objects.filter(round=current_round).select_related('user')
    return render(request, 'generator/admin_draw.html', {
        'current_round': current_round,
        'all_tickets': all_tickets
    })