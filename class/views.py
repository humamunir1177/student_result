from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Result
from .serializers import ResultSerializer
class ResultViewSet(viewsets.ModelViewSet):
    queryset = Result.objects.all()
    serializer_class = ResultSerializer
    permission_classes = [AllowAny]
    @action(detail=True, methods=["get"])
    def report_card(self, request, pk=None):
        result = self.get_object()
        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = \
            f'attachment; filename="{result.student.username}.pdf"'

        p = canvas.Canvas(response)
        p.drawString(100, 800, f"Student: {result.student.username}")
        p.drawString(100, 780, f"Subject: {result.subject}")
        p.drawString(100, 760, f"Marks: {result.marks}")
        p.drawString(100, 740, f"Grade: {result.grade}")
        p.save()

        return response
def home(request):
    return HttpResponse("Welcome")