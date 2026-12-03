# SRMS (Smart room Monitoring System)

from machine import Pin
import time

# IR Sensors
ir1 = Pin(13, Pin.IN)
ir2 = Pin(14, Pin.IN)

# PIR Sensor
pir = Pin(12, Pin.IN)

# LED
led = Pin(2, Pin.OUT)

# Counts and states
ir_count      = 0
IDLE          = 0
S1_FIRST      = 1
S2_FIRST      = 2
ir_state      = IDLE
pir_triggered = False
led_state     = False   # Tracks current LED on/off state
last_blink    = 0       # Tracks last blink time

print("Waiting 30 sec for PIR to calibrate...")
led.off()
time.sleep(30)

print("\nSystem Ready!")
print("IR counts entries/exits")
print("PIR activates only when IR count > 0")
print("LED blinks continuously while count > 0 and motion detected")
print("-" * 50)

while True:

    now = time.ticks_ms()   # Current time in milliseconds

    # ── Read sensors ──────────────────────────────────
    ir_s1 = ir1.value()
    ir_s2 = ir2.value()
    pir_v = pir.value()

    # ── IR State Machine ──────────────────────────────
    if ir_state == IDLE:
        if ir_s1 == 0 and ir_s2 == 1:
            ir_state = S1_FIRST

        elif ir_s2 == 0 and ir_s1 == 1:
            ir_state = S2_FIRST

    elif ir_state == S1_FIRST:
        if ir_s2 == 0:
            ir_count += 1
            print(f"[IR] >> Entered  |  Count : {ir_count}")
            ir_state = IDLE

        elif ir_s1 == 1:
            ir_state = IDLE

    elif ir_state == S2_FIRST:
        if ir_s1 == 0:
            ir_count -= 1
            print(f"[IR] << Exited   |  Count : {ir_count}")
            ir_state = IDLE

        elif ir_s2 == 1:
            ir_state = IDLE

    # ── PIR trigger tracking ───────────────────────────
    if pir_v == 1 and not pir_triggered:
        pir_triggered = True
        print(f"[PIR] Motion detected! | IR Count : {ir_count}")

    elif pir_v == 0:
        pir_triggered = False

    # ── LED continuous blink logic ─────────────────────
    if ir_count > 0 and pir_triggered:
        # Blink every 200ms using ticks, no sleep needed
        if time.ticks_diff(now, last_blink) >= 200:
            led_state = not led_state
            led.value(led_state)
            last_blink = now

    else:
        # Count is 0 or PIR not triggered → LED off
        led.off()
        led_state = False

    time.sleep(0.05)