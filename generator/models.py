from django.db import models
from django.contrib.auth.models import User

class Round(models.Model):
    id = models.AutoField(primary_key=True) # 회차 번호
    winning_numbers = models.CharField(max_length=50, blank=True, null=True) # ex)"1,5,23,41,42,45"
    drawn_at = models.DateTimeField(auto_now_add=True) # 추첨 일시

    def __str__(self):
        return f"제 {self.id}회 추첨"

class Ticket(models.Model):
    RANK_CHOICES = [
        ('진행중', '진행중'),
        ('1등', '1등'),
        ('2등', '2등'),
        ('3등', '3등'),
        ('4등', '4등'),
        ('5등', '5등'),
        ('낙첨', '낙첨'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE) # 구매한 사용자
    round = models.ForeignKey(Round, on_delete=models.CASCADE) # 참여 회차
    numbers = models.CharField(max_length=50) # 선택한 번호 6개
    is_automatic = models.BooleanField(default=True) # 자동 여부 (True=자동, False=수동)
    rank = models.CharField(max_length=10, choices=RANK_CHOICES, default='진행중') # 당첨 등수
    created_at = models.DateTimeField(auto_now_add=True) # 구매 일시

    def __str__(self):
        return f"{self.user.username}의 {self.round.id}회차 티켓 ({self.rank})"