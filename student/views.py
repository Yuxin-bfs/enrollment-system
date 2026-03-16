from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Student, Enrollment
from .serializers import StudentSerializer, EnrollmentSerializer


# ─── Student Views ────────────────────────────────────────────────

class StudentListCreateView(APIView):
    """
    GET  /api/students/  → List all students
    POST /api/students/  → Create a new student
    """

    def get(self, request):
        students = Student.objects.all()
        serializer = StudentSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class StudentDetailView(APIView):
    """
    GET    /api/students/<id>/  → Retrieve a single student
    PUT    /api/students/<id>/  → Update a student
    DELETE /api/students/<id>/  → Delete a student
    """

    def get_object(self, pk):
        try:
            return Student.objects.get(pk=pk)
        except Student.DoesNotExist:
            return None

    def get(self, request, pk):
        student = self.get_object(pk)
        if not student:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        student = self.get_object(pk)
        if not student:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        student = self.get_object(pk)
        if not student:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
        student.delete()
        return Response({'message': 'Student deleted successfully'}, status=status.HTTP_204_NO_CONTENT)


# ─── Enrollment Views ──────────────────────────────────────────────

class EnrollmentListCreateView(APIView):
    """
    GET  /api/enrollments/  → List all enrollments
    POST /api/enrollments/  → Enroll a student in an event
    """

    def get(self, request):
        enrollments = Enrollment.objects.all()
        serializer = EnrollmentSerializer(enrollments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = EnrollmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EnrollmentDetailView(APIView):
    """
    GET    /api/enrollments/<id>/  → Retrieve a single enrollment
    PUT    /api/enrollments/<id>/  → Update enrollment status
    DELETE /api/enrollments/<id>/  → Cancel an enrollment
    """

    def get_object(self, pk):
        try:
            return Enrollment.objects.get(pk=pk)
        except Enrollment.DoesNotExist:
            return None

    def get(self, request, pk):
        enrollment = self.get_object(pk)
        if not enrollment:
            return Response({'error': 'Enrollment not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EnrollmentSerializer(enrollment)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        enrollment = self.get_object(pk)
        if not enrollment:
            return Response({'error': 'Enrollment not found'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EnrollmentSerializer(enrollment, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        enrollment = self.get_object(pk)
        if not enrollment:
            return Response({'error': 'Enrollment not found'}, status=status.HTTP_404_NOT_FOUND)
        enrollment.delete()
        return Response({'message': 'Enrollment cancelled successfully'}, status=status.HTTP_204_NO_CONTENT)
