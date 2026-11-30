def migrate(cr, version):
    cr.execute("""
        UPDATE fleet_vehicle_maintenance_order
           SET state = CASE WHEN state = 'finished' THEN 'closed' ELSE 'diagnosis' END
         WHERE state IN ('approval', 'approved', 'finished')
    """)
