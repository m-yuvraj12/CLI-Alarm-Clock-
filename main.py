import argparse
import time
import datetime
import sys
import threading
import os

try:
    from playsound import playsound
    SOUND_ENABLED = True
except ImportError:
    SOUND_ENABLED = False
    print("Warning: 'playsound' library not found. Alarm will be silent (visual only).")

class AlarmError(Exception):
    """Custom exception for alarm errors."""
    pass

class AlarmClock:
    def __init__(self):
        self.alarm_time = None
        self.message = "Wake up!"
        self._stop_event = threading.Event()

    def set_alarm(self, time_str):
        """
        Parses time string. Supports HH:MM or 'Xs'/'Xm' format.
        """
        now = datetime.datetime.now()
        
        # Relative time logic (e.g., "10m", "30s")
        if time_str.endswith('s'):
            seconds = int(time_str[:-1])
            self.alarm_time = now + datetime.timedelta(seconds=seconds)
        elif time_str.endswith('m'):
            minutes = int(time_str[:-1])
            self.alarm_time = now + datetime.timedelta(minutes=minutes)
        # Absolute time logic (e.g., "14:30")
        elif ':' in time_str:
            try:
                alarm_today = datetime.datetime.strptime(time_str, "%H:%M")
                self.alarm_time = now.replace(hour=alarm_today.hour, minute=alarm_today.minute, second=0, microsecond=0)
                
                # If time has passed today, set for tomorrow
                if self.alarm_time < now:
                    print(f"Time {time_str} has passed today. Setting for tomorrow.")
                    self.alarm_time += datetime.timedelta(days=1)
            except ValueError:
                raise AlarmError(f"Invalid time format: {time_str}. Use HH:MM.")
        else:
            raise AlarmError(f"Unknown time format: {time_str}")

        return self.alarm_time

    def _trigger_alarm(self):
        """Executes the alarm alert using system beeps (no external file needed)."""
        print("\n" + "="*40)
        print(f"⏰ ALARM: {self.message} ⏰")
        print("="*40 + "\n")
        
        try:
            import winsound
            # Windows: Beep(Frequency, Duration)
            while not self._stop_event.is_set():
                winsound.Beep(1000, 500) 
                time.sleep(0.5)
        except ImportError:
            # Mac/Linux: Use system terminal bell
            while not self._stop_event.is_set():
                # \a is the ASCII bell character
                sys.stdout.write('\a')
                sys.stdout.flush()
                time.sleep(1)

    def start(self):
        if not self.alarm_time:
            raise AlarmError("Alarm time not set.")

        now = datetime.datetime.now()
        if self.alarm_time < now:
            raise AlarmError("Cannot set alarm in the past.")

        delta = self.alarm_time - now
        total_seconds = int(delta.total_seconds())
        
        print(f"Alarm set for {self.alarm_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Time remaining: {total_seconds} seconds")
        print("Press Ctrl+C to cancel.")

        try:
            # Sleep logic with periodic updates
            while datetime.datetime.now() < self.alarm_time:
                time.sleep(1)
            
            self._trigger_alarm()
            
        except KeyboardInterrupt:
            print("\nAlarm cancelled.")
            sys.exit(0)

def main():
    parser = argparse.ArgumentParser(description="Simple Python CLI Alarm Clock")
    parser.add_argument("time", help="Time to set alarm. Format: HH:MM (24h) or relative (e.g., 10m, 30s)")
    parser.add_argument("-m", "--message", default="Wake up!", help="Custom alarm message")
    
    args = parser.parse_args()

    alarm = AlarmClock()
    alarm.message = args.message

    try:
        target_time = alarm.set_alarm(args.time)
        alarm.start()
    except AlarmError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()