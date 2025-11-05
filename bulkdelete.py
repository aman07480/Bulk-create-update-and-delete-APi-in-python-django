class BulkProductDelete(APIView):
    def delete(self, request):
        ids = request.data.get("ids", [])
        Product.objects.filter(id__in=ids).delete()
        return Response({"message": "Products deleted successfully!"})
