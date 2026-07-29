import matplotlib.pyplot as plt

# Sample data
subjects = ['Math', 'Science', 'English', 'History', 'Computer']
marks = [85, 90, 78, 65, 95]

# Create bar chart
plt.figure(figsize=(8, 5))
plt.bar(subjects, marks, color='#2F6F5E')

# Labels and title
plt.title('Student Marks by Subject', fontsize=14, fontweight='bold')
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.ylim(0, 100)

# Show value on top of each bar
for i, mark in enumerate(marks):
    plt.text(i, mark + 1, str(mark), ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('chart.png')   # saves chart as an image
plt.show()                 # displays chart in a window
EOF
