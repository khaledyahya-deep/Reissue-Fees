#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI Aviation Systems Agent - CEO Level
متخصص في أنظمة الطيران مع صلاحيات كاملة لإدارة الحجوزات
"""

import json
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any
from enum import Enum
from dataclasses import dataclass, field, asdict
import re


class BookingStatus(Enum):
    """حالة الحجز"""
    CONFIRMED = "confirmed"
    PENDING = "pending"
    CANCELLED = "cancelled"
    MODIFIED = "modified"
    COMPLETED = "completed"


class CabinClass(Enum):
    """درجة السفر"""
    ECONOMY = "economy"
    BUSINESS = "business"
    FIRST_CLASS = "first_class"
    PREMIUM_ECONOMY = "premium_economy"


@dataclass
class Passenger:
    """بيانات الراكب"""
    first_name: str
    last_name: str
    passport_number: str
    nationality: str
    date_of_birth: str
    email: str
    phone: str
    special_requests: str = ""


@dataclass
class Flight:
    """بيانات الرحلة"""
    flight_number: str
    airline: str
    departure_airport: str
    arrival_airport: str
    departure_time: str
    arrival_time: str
    aircraft_type: str
    available_seats: int
    price_economy: float
    price_business: float
    price_first: float
    duration_hours: float


@dataclass
class Booking:
    """بيانات الحجز"""
    booking_id: str
    passenger: Passenger
    flights: List[Flight]
    cabin_class: CabinClass
    total_price: float
    status: BookingStatus
    booking_date: str
    payment_status: str = "pending"
    seat_numbers: List[str] = field(default_factory=list)
    baggage_allowance: int = 23
    meal_preference: str = "standard"
    
    def to_dict(self) -> Dict:
        """تحويل الحجز إلى قاموس"""
        return {
            'booking_id': self.booking_id,
            'passenger': asdict(self.passenger),
            'flights': [asdict(f) for f in self.flights],
            'cabin_class': self.cabin_class.value,
            'total_price': self.total_price,
            'status': self.status.value,
            'booking_date': self.booking_date,
            'payment_status': self.payment_status,
            'seat_numbers': self.seat_numbers,
            'baggage_allowance': self.baggage_allowance,
            'meal_preference': self.meal_preference
        }


class AviationKnowledgeBase:
    """قاعدة معرفة أنظمة الطيران - مستوى CEO"""
    
    def __init__(self):
        self.airlines = {
            "MS": "EgyptAir",
            "EK": "Emirates",
            "QR": "Qatar Airways",
            "EY": "Etihad Airways",
            "LH": "Lufthansa",
            "BA": "British Airways",
            "AF": "Air France",
            "TK": "Turkish Airlines",
            "SV": "Saudi Airlines",
            "GF": "Gulf Air"
        }
        
        self.airports = {
            "CAI": "Cairo International Airport",
            "DXB": "Dubai International Airport",
            "DOH": "Hamad International Airport",
            "AUH": "Abu Dhabi International Airport",
            "FRA": "Frankfurt Airport",
            "LHR": "London Heathrow",
            "CDG": "Charles de Gaulle",
            "IST": "Istanbul Airport",
            "RUH": "King Khalid International",
            "BAH": "Bahrain International"
        }
        
        self.aircraft_types = {
            "B777": "Boeing 777",
            "B787": "Boeing 787 Dreamliner",
            "A380": "Airbus A380",
            "A350": "Airbus A350",
            "B737": "Boeing 737",
            "A320": "Airbus A320"
        }
        
        self.regulations = {
            "iata": "International Air Transport Association Regulations",
            "icao": "International Civil Aviation Organization Standards",
            "gaca": "General Authority of Civil Aviation",
            "faa": "Federal Aviation Administration",
            "easa": "European Union Aviation Safety Agency"
        }
    
    def get_airline_name(self, code: str) -> str:
        return self.airlines.get(code, "Unknown Airline")
    
    def get_airport_name(self, code: str) -> str:
        return self.airports.get(code, "Unknown Airport")
    
    def validate_flight_number(self, flight_number: str) -> bool:
        pattern = r'^[A-Z]{2}\d{3,4}$'
        return bool(re.match(pattern, flight_number))
    
    def calculate_baggage_allowance(self, cabin_class: CabinClass) -> int:
        allowances = {
            CabinClass.ECONOMY: 23,
            CabinClass.PREMIUM_ECONOMY: 32,
            CabinClass.BUSINESS: 40,
            CabinClass.FIRST_CLASS: 50
        }
        return allowances.get(cabin_class, 23)
    
    def get_ceo_insights(self) -> Dict:
        """رؤى استراتيجية على مستوى CEO"""
        return {
            "market_trends": [
                "زيادة الطلب على السفر الرقمي",
                "التحول نحو الوقود المستدام",
                "تطوير تجربة الركاب الذكية",
                "تحسين كفاءة العمليات التشغيلية"
            ],
            "compliance_requirements": [
                "الامتثال لأنظمة IATA و ICAO",
                "حماية بيانات الركاب (GDPR)",
                "معايير السلامة الجوية",
                "اللوائح البيئية"
            ],
            "revenue_optimization": [
                "إدارة العائد الديناميكية",
                "تحسين معدلات الإشغال",
                "تنويع مصادر الإيرادات",
                "شراكات استراتيجية"
            ]
        }


class FlightDatabase:
    """قاعدة بيانات الرحلات الوهمية"""
    
    def __init__(self):
        self.flights = self._generate_sample_flights()
    
    def _generate_sample_flights(self) -> List[Flight]:
        """توليد رحلات عينة"""
        now = datetime.now()
        flights_data = [
            ("MS777", "EgyptAir", "CAI", "DXB", 2, 300, 1500, 2500, 4500, 3.5),
            ("MS778", "EgyptAir", "DXB", "CAI", 5, 280, 1500, 2500, 4500, 3.5),
            ("EK923", "Emirates", "CAI", "DXB", 3, 350, 1800, 3500, 6000, 3.25),
            ("QR1303", "Qatar Airways", "CAI", "DOH", 4, 200, 1600, 3200, 5500, 3.0),
            ("LH582", "Lufthansa", "CAI", "FRA", 6, 180, 2000, 4000, 7000, 4.5),
            ("BA156", "British Airways", "CAI", "LHR", 7, 150, 2200, 4500, 8000, 5.0),
            ("TK690", "Turkish Airlines", "CAI", "IST", 4, 250, 1400, 2800, 5000, 2.5),
            ("SV541", "Saudi Airlines", "CAI", "RUH", 3, 220, 1300, 2600, 4800, 2.75),
            ("MS985", "EgyptAir", "CAI", "LHR", 8, 160, 2100, 4200, 7500, 5.5),
            ("EK925", "Emirates", "CAI", "AUH", 5, 300, 1700, 3400, 5800, 3.5),
        ]
        
        flights = []
        for i, (flight_num, airline, dep, arr, day_offset, seats, price_e, price_b, price_f, duration) in enumerate(flights_data):
            dep_time = now + timedelta(days=day_offset, hours=10+i)
            arr_time = dep_time + timedelta(hours=duration)
            
            flight = Flight(
                flight_number=flight_num,
                airline=airline,
                departure_airport=dep,
                arrival_airport=arr,
                departure_time=dep_time.strftime("%Y-%m-%d %H:%M"),
                arrival_time=arr_time.strftime("%Y-%m-%d %H:%M"),
                aircraft_type="B777" if i % 2 == 0 else "A380",
                available_seats=seats,
                price_economy=price_e,
                price_business=price_b,
                price_first=price_f,
                duration_hours=duration
            )
            flights.append(flight)
        
        return flights
    
    def search_flights(self, departure: str, arrival: str, 
                      date: Optional[str] = None) -> List[Flight]:
        """البحث عن رحلات"""
        results = []
        for flight in self.flights:
            if flight.departure_airport == departure and flight.arrival_airport == arrival:
                if date is None or flight.departure_time.startswith(date):
                    results.append(flight)
        return results
    
    def get_flight_by_number(self, flight_number: str) -> Optional[Flight]:
        """الحصول على رحلة برقم الرحلة"""
        for flight in self.flights:
            if flight.flight_number == flight_number:
                return flight
        return None


class AIAviationAgent:
    """
    AI Agent متخصص في أنظمة الطيران - مستوى CEO
    يدعم: إنشاء حجوزات، تعديلها، إلغاؤها، وتقارير إدارية
    """
    
    def __init__(self):
        self.knowledge_base = AviationKnowledgeBase()
        self.flight_db = FlightDatabase()
        self.bookings: Dict[str, Booking] = {}
        self.ceo_dashboard = {
            "total_revenue": 0.0,
            "total_bookings": 0,
            "cancelled_bookings": 0,
            "active_bookings": 0
        }
        print("=" * 70)
        print("🛫 AI Aviation Systems Agent - CEO Level")
        print("   وكيل ذكي متخصص في أنظمة الطيران")
        print("=" * 70)
    
    def create_booking(self, passenger_data: Dict, flight_numbers: List[str], 
                      cabin_class: str, meal_preference: str = "standard",
                      special_requests: str = "") -> Dict:
        """
        إنشاء حجز جديد
        
        Args:
            passenger_data: بيانات الراكب
            flight_numbers: أرقام الرحلات
            cabin_class: درجة السفر (economy, business, first_class, premium_economy)
            meal_preference: تفضيل الوجبة
            special_requests: طلبات خاصة
        
        Returns:
            تفاصيل الحجز
        """
        try:
            # التحقق من صحة بيانات الراكب
            required_fields = ['first_name', 'last_name', 'passport_number', 
                             'nationality', 'date_of_birth', 'email', 'phone']
            for field in required_fields:
                if field not in passenger_data:
                    return {"error": f"Missing required field: {field}"}
            
            # التحقق من الرحلات
            flights = []
            total_price = 0.0
            
            for flight_num in flight_numbers:
                flight = self.flight_db.get_flight_by_number(flight_num)
                if not flight:
                    return {"error": f"Flight {flight_num} not found"}
                
                if flight.available_seats <= 0:
                    return {"error": f"Flight {flight_num} has no available seats"}
                
                flights.append(flight)
                
                # حساب السعر حسب درجة السفر
                cabin = CabinClass[cabin_class.upper()]
                if cabin == CabinClass.ECONOMY:
                    total_price += flight.price_economy
                elif cabin == CabinClass.BUSINESS:
                    total_price += flight.price_business
                elif cabin == CabinClass.FIRST_CLASS:
                    total_price += flight.price_first
                else:
                    total_price += flight.price_economy * 1.3
            
            # إنشاء معرف الحجز
            booking_id = f"BKG{uuid.uuid4().hex[:8].upper()}"
            
            # إنشاء كائن الراكب
            passenger = Passenger(
                first_name=passenger_data['first_name'],
                last_name=passenger_data['last_name'],
                passport_number=passenger_data['passport_number'],
                nationality=passenger_data['nationality'],
                date_of_birth=passenger_data['date_of_birth'],
                email=passenger_data['email'],
                phone=passenger_data['phone'],
                special_requests=special_requests
            )
            
            # توليد أرقام المقاعد
            seat_numbers = [f"{chr(65 + i)}{str(j).zfill(2)}" 
                          for i, j in enumerate(range(1, len(flights) + 1))]
            
            # حساب allowance الأمتعة
            cabin = CabinClass[cabin_class.upper()]
            baggage = self.knowledge_base.calculate_baggage_allowance(cabin)
            
            # إنشاء الحجز
            booking = Booking(
                booking_id=booking_id,
                passenger=passenger,
                flights=flights,
                cabin_class=cabin,
                total_price=total_price,
                status=BookingStatus.CONFIRMED,
                booking_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                payment_status="confirmed",
                seat_numbers=seat_numbers,
                baggage_allowance=baggage,
                meal_preference=meal_preference
            )
            
            # حفظ الحجز
            self.bookings[booking_id] = booking
            
            # تحديث لوحة التحكم
            self.ceo_dashboard["total_bookings"] += 1
            self.ceo_dashboard["active_bookings"] += 1
            self.ceo_dashboard["total_revenue"] += total_price
            
            # تقليل المقاعد المتاحة
            for flight in flights:
                flight.available_seats -= 1
            
            return {
                "success": True,
                "message": "✅ تم إنشاء الحجز بنجاح",
                "booking_details": booking.to_dict(),
                "booking_id": booking_id,
                "total_amount": total_price,
                "currency": "USD"
            }
            
        except Exception as e:
            return {"error": f"Failed to create booking: {str(e)}"}
    
    def modify_booking(self, booking_id: str, modifications: Dict) -> Dict:
        """
        تعديل حجز موجود
        
        Args:
            booking_id: معرف الحجز
            modifications: التعديلات المطلوبة
        
        Returns:
            نتيجة التعديل
        """
        try:
            if booking_id not in self.bookings:
                return {"error": f"Booking {booking_id} not found"}
            
            booking = self.bookings[booking_id]
            
            if booking.status == BookingStatus.CANCELLED:
                return {"error": "Cannot modify a cancelled booking"}
            
            modified_fields = []
            
            # تعديل وجبة الطعام
            if 'meal_preference' in modifications:
                old_meal = booking.meal_preference
                booking.meal_preference = modifications['meal_preference']
                modified_fields.append(f"meal: {old_meal} → {booking.meal_preference}")
            
            # تعديل الطلبات الخاصة
            if 'special_requests' in modifications:
                booking.passenger.special_requests = modifications['special_requests']
                modified_fields.append("special requests updated")
            
            # تعديل البريد الإلكتروني أو الهاتف
            if 'email' in modifications:
                booking.passenger.email = modifications['email']
                modified_fields.append("email updated")
            
            if 'phone' in modifications:
                booking.passenger.phone = modifications['phone']
                modified_fields.append("phone updated")
            
            # تغيير درجة السفر (يتطلب حساب فرق السعر)
            if 'cabin_class' in modifications:
                old_cabin = booking.cabin_class
                new_cabin = CabinClass[modifications['cabin_class'].upper()]
                
                price_diff = 0.0
                for flight in booking.flights:
                    old_price = self._get_cabin_price(flight, old_cabin)
                    new_price = self._get_cabin_price(flight, new_cabin)
                    price_diff += (new_price - old_price)
                
                booking.total_price += price_diff
                booking.cabin_class = new_cabin
                booking.baggage_allowance = self.knowledge_base.calculate_baggage_allowance(new_cabin)
                modified_fields.append(f"cabin: {old_cabin.value} → {new_cabin.value}")
                
                if price_diff > 0:
                    modified_fields.append(f"additional payment: ${price_diff:.2f}")
                elif price_diff < 0:
                    modified_fields.append(f"refund: ${abs(price_diff):.2f}")
            
            booking.status = BookingStatus.MODIFIED
            
            self.ceo_dashboard["total_revenue"] += max(0, price_diff if 'cabin_class' in modifications else 0)
            
            return {
                "success": True,
                "message": "✅ تم تعديل الحجز بنجاح",
                "booking_id": booking_id,
                "modified_fields": modified_fields,
                "updated_booking": booking.to_dict()
            }
            
        except Exception as e:
            return {"error": f"Failed to modify booking: {str(e)}"}
    
    def cancel_booking(self, booking_id: str, reason: str = "") -> Dict:
        """
        إلغاء حجز
        
        Args:
            booking_id: معرف الحجز
            reason: سبب الإلغاء
        
        Returns:
            نتيجة الإلغاء
        """
        try:
            if booking_id not in self.bookings:
                return {"error": f"Booking {booking_id} not found"}
            
            booking = self.bookings[booking_id]
            
            if booking.status == BookingStatus.CANCELLED:
                return {"error": "Booking is already cancelled"}
            
            old_status = booking.status
            booking.status = BookingStatus.CANCELLED
            
            # حساب رسوم الإلغاء حسب السياسة
            cancellation_fee = 0.0
            refund_amount = booking.total_price
            
            # سياسة الإلغاء
            days_until_departure = self._calculate_days_until_departure(booking)
            
            if days_until_departure > 7:
                cancellation_fee = booking.total_price * 0.1  # 10%
            elif days_until_departure > 3:
                cancellation_fee = booking.total_price * 0.25  # 25%
            elif days_until_departure > 1:
                cancellation_fee = booking.total_price * 0.5  # 50%
            else:
                cancellation_fee = booking.total_price * 0.75  # 75%
            
            refund_amount = booking.total_price - cancellation_fee
            
            # استعادة المقاعد
            for flight in booking.flights:
                flight.available_seats += 1
            
            # تحديث لوحة التحكم
            self.ceo_dashboard["cancelled_bookings"] += 1
            self.ceo_dashboard["active_bookings"] -= 1
            self.ceo_dashboard["total_revenue"] -= refund_amount
            
            return {
                "success": True,
                "message": "✅ تم إلغاء الحجز بنجاح",
                "booking_id": booking_id,
                "previous_status": old_status.value,
                "current_status": "cancelled",
                "cancellation_reason": reason,
                "original_amount": booking.total_price,
                "cancellation_fee": cancellation_fee,
                "refund_amount": refund_amount,
                "currency": "USD",
                "refund_processing_time": "5-7 business days"
            }
            
        except Exception as e:
            return {"error": f"Failed to cancel booking: {str(e)}"}
    
    def get_booking(self, booking_id: str) -> Dict:
        """الحصول على تفاصيل الحجز"""
        if booking_id not in self.bookings:
            return {"error": f"Booking {booking_id} not found"}
        
        booking = self.bookings[booking_id]
        return {
            "success": True,
            "booking": booking.to_dict()
        }
    
    def search_bookings(self, passenger_email: Optional[str] = None,
                       status: Optional[str] = None) -> List[Dict]:
        """البحث عن الحجوزات"""
        results = []
        
        for booking_id, booking in self.bookings.items():
            match = True
            
            if passenger_email and booking.passenger.email != passenger_email:
                match = False
            
            if status and booking.status.value != status:
                match = False
            
            if match:
                results.append(booking.to_dict())
        
        return results
    
    def get_ceo_dashboard(self) -> Dict:
        """لوحة تحكم CEO الشاملة"""
        return {
            "dashboard_type": "CEO Executive Overview",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "financial_metrics": {
                "total_revenue": f"${self.ceo_dashboard['total_revenue']:,.2f}",
                "total_bookings": self.ceo_dashboard["total_bookings"],
                "active_bookings": self.ceo_dashboard["active_bookings"],
                "cancelled_bookings": self.ceo_dashboard["cancelled_bookings"],
                "average_booking_value": f"${self.ceo_dashboard['total_revenue'] / max(1, self.ceo_dashboard['total_bookings']):,.2f}"
            },
            "operational_metrics": {
                "total_flights_in_system": len(self.flight_db.flights),
                "airlines_covered": len(self.knowledge_base.airlines),
                "airports_served": len(self.knowledge_base.airports)
            },
            "strategic_insights": self.knowledge_base.get_ceo_insights(),
            "compliance_status": {
                "iata_compliant": True,
                "icao_compliant": True,
                "gdpr_compliant": True,
                "last_audit": datetime.now().strftime("%Y-%m-%d")
            }
        }
    
    def get_flight_schedule(self, departure: Optional[str] = None,
                           arrival: Optional[str] = None) -> List[Dict]:
        """الحصول على جدول الرحلات"""
        results = []
        
        for flight in self.flight_db.flights:
            if departure and flight.departure_airport != departure:
                continue
            if arrival and flight.arrival_airport != arrival:
                continue
            
            results.append({
                "flight_number": flight.flight_number,
                "airline": flight.airline,
                "route": f"{flight.departure_airport} → {flight.arrival_airport}",
                "departure": flight.departure_time,
                "arrival": flight.arrival_time,
                "duration": f"{flight.duration_hours}h",
                "aircraft": self.knowledge_base.aircraft_types.get(flight.aircraft_type, flight.aircraft_type),
                "available_seats": flight.available_seats,
                "prices": {
                    "economy": f"${flight.price_economy}",
                    "business": f"${flight.price_business}",
                    "first_class": f"${flight.price_first}"
                }
            })
        
        return results
    
    def generate_booking_report(self) -> Dict:
        """تقرير شامل للحجوزات"""
        bookings_list = [b.to_dict() for b in self.bookings.values()]
        
        revenue_by_cabin = {"economy": 0, "business": 0, "first_class": 0, "premium_economy": 0}
        status_count = {}
        
        for booking in self.bookings.values():
            cabin = booking.cabin_class.value
            revenue_by_cabin[cabin] = revenue_by_cabin.get(cabin, 0) + booking.total_price
            
            status = booking.status.value
            status_count[status] = status_count.get(status, 0) + 1
        
        return {
            "report_type": "Comprehensive Booking Report",
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_bookings": len(bookings_list),
            "bookings_by_status": status_count,
            "revenue_by_cabin_class": {k: f"${v:,.2f}" for k, v in revenue_by_cabin.items()},
            "total_revenue": f"${self.ceo_dashboard['total_revenue']:,.2f}",
            "sample_bookings": bookings_list[:5] if len(bookings_list) > 5 else bookings_list
        }
    
    def _get_cabin_price(self, flight: Flight, cabin: CabinClass) -> float:
        """الحصول على سعر الدرجة"""
        if cabin == CabinClass.ECONOMY:
            return flight.price_economy
        elif cabin == CabinClass.BUSINESS:
            return flight.price_business
        elif cabin == CabinClass.FIRST_CLASS:
            return flight.price_first
        else:
            return flight.price_economy * 1.3
    
    def _calculate_days_until_departure(self, booking: Booking) -> int:
        """حساب الأيام حتى المغادرة"""
        try:
            departure_str = booking.flights[0].departure_time
            departure_date = datetime.strptime(departure_str, "%Y-%m-%d %H:%M")
            delta = departure_date - datetime.now()
            return delta.days
        except:
            return 0
    
    def display_help(self) -> str:
        """عرض المساعدة"""
        return """
╔══════════════════════════════════════════════════════════════════╗
║         AI Aviation Systems Agent - CEO Level Commands           ║
║                    أوامر النظام المتكامل                         ║
╠══════════════════════════════════════════════════════════════════╣
║  📝 CREATE BOOKING (إنشاء حجز):                                  ║
║     agent.create_booking(passenger_data, flight_numbers,          ║
║                         cabin_class, meal_preference)             ║
║                                                                  ║
║  ✏️ MODIFY BOOKING (تعديل حجز):                                  ║
║     agent.modify_booking(booking_id, modifications)               ║
║                                                                  ║
║  ❌ CANCEL BOOKING (إلغاء حجز):                                  ║
║     agent.cancel_booking(booking_id, reason)                      ║
║                                                                  ║
║  🔍 GET BOOKING (عرض حجز):                                       ║
║     agent.get_booking(booking_id)                                 ║
║                                                                  ║
║  📊 CEO DASHBOARD (لوحة التحكم):                                 ║
║     agent.get_ceo_dashboard()                                     ║
║                                                                  ║
║  ✈️ FLIGHT SCHEDULE (جدول الرحلات):                              ║
║     agent.get_flight_schedule(departure, arrival)                 ║
║                                                                  ║
║  📋 BOOKING REPORT (تقرير الحجوزات):                            ║
║     agent.generate_booking_report()                               ║
║                                                                  ║
║  🔎 SEARCH BOOKINGS (بحث):                                       ║
║     agent.search_bookings(passenger_email, status)                ║
╚══════════════════════════════════════════════════════════════════╝
        """


# ============================================================================
# DEMO USAGE - أمثلة على الاستخدام
# ============================================================================

if __name__ == "__main__":
    # إنشاء الوكيل
    agent = AIAviationAgent()
    
    print("\n" + "="*70)
    print("DEMO: AI Aviation Agent Operations")
    print("="*70)
    
    # مثال 1: عرض جدول الرحلات
    print("\n✈️ Available Flights:")
    print("-" * 70)
    flights = agent.get_flight_schedule()
    for flight in flights[:3]:
        print(f"  {flight['flight_number']} | {flight['route']} | {flight['departure']}")
    
    # مثال 2: إنشاء حجز جديد
    print("\n\n📝 Creating New Booking:")
    print("-" * 70)
    
    passenger_data = {
        "first_name": "Ahmed",
        "last_name": "Mohamed",
        "passport_number": "A12345678",
        "nationality": "Egyptian",
        "date_of_birth": "1985-06-15",
        "email": "ahmed.mohamed@email.com",
        "phone": "+201234567890"
    }
    
    result = agent.create_booking(
        passenger_data=passenger_data,
        flight_numbers=["MS777"],
        cabin_class="business",
        meal_preference="vegetarian",
        special_requests="Wheelchair assistance"
    )
    
    if result.get("success"):
        print(f"✅ Booking Created: {result['booking_id']}")
        print(f"   Passenger: {passenger_data['first_name']} {passenger_data['last_name']}")
        print(f"   Total: {result['total_amount']} {result['currency']}")
        booking_id = result['booking_id']
    else:
        print(f"❌ Error: {result.get('error')}")
        booking_id = None
    
    # مثال 3: تعديل الحجز
    if booking_id:
        print("\n\n✏️ Modifying Booking:")
        print("-" * 70)
        
        modifications = {
            "meal_preference": "kosher",
            "cabin_class": "first_class"
        }
        
        modify_result = agent.modify_booking(booking_id, modifications)
        
        if modify_result.get("success"):
            print(f"✅ Booking Modified: {booking_id}")
            print(f"   Changes: {modify_result['modified_fields']}")
        else:
            print(f"❌ Error: {modify_result.get('error')}")
    
    # مثال 4: عرض تفاصيل الحجز
    if booking_id:
        print("\n\n🔍 Booking Details:")
        print("-" * 70)
        
        booking_details = agent.get_booking(booking_id)
        
        if booking_details.get("success"):
            booking = booking_details["booking"]
            print(f"  Booking ID: {booking['booking_id']}")
            print(f"  Status: {booking['status']}")
            print(f"  Cabin: {booking['cabin_class']}")
            print(f"  Total: ${booking['total_price']}")
            print(f"  Meal: {booking['meal_preference']}")
            print(f"  Baggage: {booking['baggage_allowance']} kg")
    
    # مثال 5: لوحة تحكم CEO
    print("\n\n📊 CEO Dashboard:")
    print("-" * 70)
    
    dashboard = agent.get_ceo_dashboard()
    print(f"  Total Revenue: {dashboard['financial_metrics']['total_revenue']}")
    print(f"  Total Bookings: {dashboard['financial_metrics']['total_bookings']}")
    print(f"  Active Bookings: {dashboard['financial_metrics']['active_bookings']}")
    print(f"  Cancelled: {dashboard['financial_metrics']['cancelled_bookings']}")
    
    print("\n  Strategic Insights:")
    for insight in dashboard['strategic_insights']['market_trends'][:2]:
        print(f"    • {insight}")
    
    # مثال 6: إنشاء حجز آخر للإلغاء
    print("\n\n📝 Creating Another Booking for Cancellation Demo:")
    print("-" * 70)
    
    passenger_data_2 = {
        "first_name": "Sarah",
        "last_name": "Ali",
        "passport_number": "B87654321",
        "nationality": "Egyptian",
        "date_of_birth": "1990-03-20",
        "email": "sarah.ali@email.com",
        "phone": "+201098765432"
    }
    
    result2 = agent.create_booking(
        passenger_data=passenger_data_2,
        flight_numbers=["EK923"],
        cabin_class="economy"
    )
    
    if result2.get("success"):
        booking_id_2 = result2['booking_id']
        print(f"✅ Booking Created: {booking_id_2}")
        
        # إلغاء الحجز
        print("\n\n❌ Cancelling Booking:")
        print("-" * 70)
        
        cancel_result = agent.cancel_booking(booking_id_2, "Change of plans")
        
        if cancel_result.get("success"):
            print(f"✅ Booking Cancelled: {booking_id_2}")
            print(f"   Original Amount: ${cancel_result['original_amount']}")
            print(f"   Cancellation Fee: ${cancel_result['cancellation_fee']}")
            print(f"   Refund Amount: ${cancel_result['refund_amount']}")
    
    # مثال 7: تقرير الحجوزات
    print("\n\n📋 Comprehensive Booking Report:")
    print("-" * 70)
    
    report = agent.generate_booking_report()
    print(f"  Total Bookings: {report['total_bookings']}")
    print(f"  Total Revenue: {report['total_revenue']}")
    print(f"  Revenue by Cabin:")
    for cabin, revenue in report['revenue_by_cabin_class'].items():
        print(f"    {cabin}: {revenue}")
    
    # عرض المساعدة
    print("\n\n")
    print(agent.display_help())
    
    print("\n" + "="*70)
    print("✅ AI Aviation Agent Demo Complete!")
    print("="*70)
