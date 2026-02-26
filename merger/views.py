import os
import uuid
import pandas as pd
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.conf import settings
from django.contrib import messages
from .models import MergeSession


def index(request):
    sessions = MergeSession.objects.all()[:10]
    return render(request, 'merger/index.html', {'sessions': sessions})


def upload_and_merge(request):
    if request.method != 'POST':
        return redirect('index')

    file1 = request.FILES.get('file1')
    file2 = request.FILES.get('file2')
    match_column = request.POST.get('match_column', '').strip()
    match_mode = request.POST.get('match_mode', 'column')  # 'column' or 'all'

    if not file1 or not file2:
        messages.error(request, 'Please upload both Excel files.')
        return redirect('index')

    try:
        df1 = pd.read_excel(file1, engine='openpyxl')
        df2 = pd.read_excel(file2, engine='openpyxl')

        # Strip whitespace from column names
        df1.columns = df1.columns.str.strip()
        df2.columns = df2.columns.str.strip()

        if match_mode == 'all':
            # Find common columns first
            common_cols = list(set(df1.columns) & set(df2.columns))
            if not common_cols:
                messages.error(request, 'No common columns found between the two files.')
                return redirect('index')
            merged = pd.merge(df1[common_cols], df2[common_cols], on=common_cols, how='inner')
            col_used = ', '.join(common_cols)
        else:
            if not match_column:
                messages.error(request, 'Please specify a column name to match on.')
                return redirect('index')
            if match_column not in df1.columns:
                messages.error(request, f'Column "{match_column}" not found in File 1. Available: {", ".join(df1.columns)}')
                return redirect('index')
            if match_column not in df2.columns:
                messages.error(request, f'Column "{match_column}" not found in File 2. Available: {", ".join(df2.columns)}')
                return redirect('index')
            merged = pd.merge(df1, df2, on=match_column, how='inner', suffixes=('_file1', '_file2'))
            col_used = match_column

        # Save output file
        output_filename = f'common_records_{uuid.uuid4().hex[:8]}.xlsx'
        output_dir = os.path.join(settings.MEDIA_ROOT, 'outputs')
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, output_filename)
        merged.to_excel(output_path, index=False)

        session = MergeSession.objects.create(
            file1_name=file1.name,
            file2_name=file2.name,
            column_used=col_used,
            total_rows_file1=len(df1),
            total_rows_file2=len(df2),
            common_rows=len(merged),
            output_file=f'outputs/{output_filename}',
        )

        return redirect('result', pk=session.pk)

    except Exception as e:
        messages.error(request, f'Error processing files: {str(e)}')
        return redirect('index')


def result(request, pk):
    session = get_object_or_404(MergeSession, pk=pk)
    return render(request, 'merger/result.html', {'session': session})


def download(request, pk):
    session = get_object_or_404(MergeSession, pk=pk)
    if session.output_file:
        file_path = os.path.join(settings.MEDIA_ROOT, str(session.output_file))
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                response = HttpResponse(
                    f.read(),
                    content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                )
                response['Content-Disposition'] = f'attachment; filename="common_records.xlsx"'
                return response
    messages.error(request, 'File not found.')
    return redirect('index')


def get_columns(request):
    """AJAX endpoint to get columns from uploaded files."""
    file = request.FILES.get('file')
    if not file:
        return JsonResponse({'error': 'No file provided'}, status=400)
    try:
        df = pd.read_excel(file, engine='openpyxl', nrows=0)
        cols = [c.strip() for c in df.columns.tolist()]
        return JsonResponse({'columns': cols})
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
