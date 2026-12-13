import unittest
from safe_queries import delete_hours,insert_hours,select_students_by_name
class T(unittest.TestCase):
    def test_input_not_in_sql(self):
        evil="x'; DROP TABLE students; --"; sql,params=select_students_by_name(evil)
        self.assertNotIn(evil,sql); self.assertEqual(params,(evil,))
    def test_insert(self):
        sql,params=insert_hours(1,2.5,"2020-01-01","cleanup")
        self.assertEqual(sql.count("%s"),4); self.assertEqual(len(params),4)
    def test_delete_student_only(self):
        sql,params=delete_hours(7); self.assertNotIn("activity",sql); self.assertEqual(params,(7,))
if __name__=="__main__": unittest.main()
