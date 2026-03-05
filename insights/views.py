from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count
from journals.models import SymptomEntry


@login_required
def symptom_insights(request):
    entries = SymptomEntry.objects.filter(user=request.user).order_by('date')

    total_logs = entries.count()

    avg_severity = entries.aggregate(
        Avg('severity')
    )['severity__avg']

    most_common = (
        entries.values('symptom__name')
        .annotate(count=Count('symptom'))
        .order_by('-count')
        .first()
    )

    most_common_symptom = (
        most_common['symptom__name']
        if most_common else None
    )

    labels = [str(entry.date) for entry in entries]
    data = [entry.severity for entry in entries]

    context = {
        'labels': labels,
        'data': data,
        'chart': entries.exists(),
        'total_logs': total_logs,
        'avg_severity': round(avg_severity, 2) if avg_severity else None,
        'most_common_symptom': most_common_symptom
    }

    return render(request, 'insights/symptom_insights.html', context)
