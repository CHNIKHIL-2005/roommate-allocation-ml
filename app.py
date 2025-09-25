from flask import Flask, render_template, request, send_file
from model.clustering import allocate_roommates
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['file']
        # Default groups = 10
        n_groups = int(request.form.get('n_groups', 10))
        df = allocate_roommates(file, n_clusters=n_groups)

        # Summary stats
        total_students = len(df)
        total_groups = df['Roommate_Group'].nunique()
        students_per_group = round(total_students / total_groups, 1)
        largest_group = df['Roommate_Group'].value_counts().max()
        smallest_group = df['Roommate_Group'].value_counts().min()

        # Chart.js data
        group_counts = df['Roommate_Group'].value_counts().tolist()
        group_labels = df['Roommate_Group'].unique().tolist()

        # Ensure folders
        os.makedirs('data', exist_ok=True)
        os.makedirs('static', exist_ok=True)

        # Save CSV
        csv_path = os.path.join('data', 'sample_students_allocated.csv')
        df.to_csv(csv_path, index=False)

        # HTML table
        table_html = df.to_html(classes='table table-striped table-hover', index=False, escape=False)

        # Matplotlib chart
        plt.figure(figsize=(6,4))
        df['Roommate_Group'].value_counts().plot(
            kind='bar', 
            color=['#3498db','#e74c3c','#2ecc71','#f1c40f','#9b59b6','#f39c12','#1abc9c','#e67e22','#95a5a6','#34495e'][:total_groups]
        )
        plt.title('Number of Students per Group')
        plt.xlabel('Group')
        plt.ylabel('Count')
        plt.tight_layout()
        chart_path = os.path.join('static', 'chart.png')
        plt.savefig(chart_path)
        plt.close()

        return render_template('result.html',
                               table=table_html,
                               total_students=total_students,
                               total_groups=total_groups,
                               students_per_group=students_per_group,
                               largest_group=largest_group,
                               smallest_group=smallest_group,
                               group_labels=group_labels,
                               group_counts=group_counts,
                               matplotlib_chart='chart.png')

    return render_template('index.html')


@app.route('/download_csv')
def download_csv():
    return send_file('data/sample_students_allocated.csv', as_attachment=True)


@app.route('/download_chart')
def download_chart():
    return send_file('static/chart.png', as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True)
