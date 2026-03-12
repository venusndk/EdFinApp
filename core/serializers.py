from rest_framework import serializers
from core.models import Testing, Transaction, Budget, Category

class TestingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Testing
        fields = ['id', 'name', 'description']

class TestingNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testing
        fields = ['id', 'name']

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['id', 'user', 'title', 'amount', 'transaction_type', 'category', 'date', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than zero.")
        return value

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError("Title cannot be blank.")
        return value

    def validate(self, data):
        transaction_type = data.get('transaction_type')
        category = data.get('category')
        if transaction_type == 'income' and not category:
            raise serializers.ValidationError({"category": "Category is required for income transactions."})
        return data

class BudgetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Budget
        fields = ['id', 'user', 'name', 'limit_amount', 'month']
        read_only_fields = ['id', 'user']

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_name(self, value):
        existing = Category.objects.filter(name__iexact=value)
        if self.instance:
            existing = existing.exclude(id=self.instance.id)
            
        if existing.exists():
            raise serializers.ValidationError("Category with this name already exists.")
        return value