# 10. Merge two dictionaries. If a key exists in both dictionaries, use the
#value from the second dictionary.
student_marks={
    "a":30,"b":50
}
student_update={
    "a":40,"b":50,"c":60,"d":70
}
student_marks.update(student_update)
print(student_marks)


