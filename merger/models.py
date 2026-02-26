from django.db import models

class MergeSession(models.Model):
    file1_name = models.CharField(max_length=255)
    file2_name = models.CharField(max_length=255)
    column_used = models.CharField(max_length=255)
    total_rows_file1 = models.IntegerField(default=0)
    total_rows_file2 = models.IntegerField(default=0)
    common_rows = models.IntegerField(default=0)
    output_file = models.FileField(upload_to='outputs/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Merge: {self.file1_name} ∩ {self.file2_name} ({self.common_rows} rows)"
