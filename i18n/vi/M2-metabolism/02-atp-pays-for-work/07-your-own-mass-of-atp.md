---
title: Lượng ATP nặng bằng chính bạn
source: content/M2-metabolism/02-atp-pays-for-work/07-your-own-mass-of-atp.md
source_hash: "12c3cd74"
translator: agent:m2-ch02
reviewed_by: ""
---

Hãy hình dung bạn phải mua ở cửa hàng và xách về nhà lượng ATP mà các tế bào của bạn dùng trong *một ngày*. Bạn cần cái túi to cỡ nào? Hãy lấy lại con số bạn đã đoán ở đầu chương, rồi ta đếm.

## Tính tay cho một ngày

::: estimate est:m2-02-atp-a-day (Bao nhiêu ATP trong một ngày?)
*Ta cần gì.* Năng lượng mà một người chuyển hoá, phần của nó đi qua ATP, và tiền công cho mỗi mol.

*Năng lượng.* Một người lớn nghỉ ngơi toả khoảng 100 oát, bằng một bóng đèn sợi đốt kiểu cũ [@milo2015]. Một ngày có 86 400 giây, vậy là $100 \times 86400 = 8.64 \times 10^{6}$ jun, tức 8 640 kilôjun.

*Phần đi qua ATP.* Ta lấy 40 phần trăm. Đây là một giả định. Chương 7, Chuỗi hô hấp, sẽ đếm xem một glucose cho được bao nhiêu.

*Tiền công.* Ta lấy \qty{50}{kJ/mol}, gần các giá trị trong tế bào ở @sec:the-price-in-three-cells.

*Lượng chất.* $8640 \times 0.40/50 = 69$ mol.

*Khối lượng.* Một mol ATP nặng 507 gam. Vậy $69 \times 0.507 = 35$ kilôgam.
:::

Ba mươi lăm kilôgam một ngày, cho một người ngồi yên. Người đào đất hay chạy thì cần nhiều hơn.

Trong cơ thể không có nhiều ATP đến thế. Cũng những phân tử ấy đi vòng, như những tấm thẻ gửi áo của một nhà hát: vài trăm tấm phục vụ hàng nghìn, hàng vạn khách trong một năm, vì tấm nào cũng quay lại.

::: definition def:m2-02-atp-turnover (Sự luân chuyển ATP) {lean="none: a rate with a unit, defined in words"}
**Sự luân chuyển ATP** của một tế bào, một mô hay một cơ thể là lượng ATP bị tách, rồi được làm lại, trong một đơn vị thời gian. Chia cho lượng đang có, nó cho biết mỗi phân tử đi được bao nhiêu vòng trong thời gian ấy.
:::

## Vì sao người khác nói 65 kilôgam

Mở một quyển sách khác, bạn có thể thấy 65 kilôgam, cỡ khối lượng của cả một người lớn. Bạn đã gặp con số này trong Tập C1. Nó bắt nguồn từ một bài ngắn của Peter Rich trên *Nature* năm 2003 [@rich2003b]. Ai đúng?

Rich bắt đầu từ một người trung bình, nghỉ ngơi, chuyển hoá 420 kilôjun mỗi giờ. Đó là 117 oát, nhiều hơn 100 của ta. Rồi bài của Rich có $9 \times 10^{20}$ phân tử ATP được làm ra mỗi giây. Trong một ngày, đó là 129 mol, tức 65 kilôgam. Nếu mỗi mol đáng 50 kilôjun, thì 64 phần trăm năng lượng của thức ăn phải đã đi qua ATP. Ta thì lấy 40.

| Ta giả định gì | ATP trong một ngày |
| --- | --- |
| 100 W, phần 40 phần trăm, 50 kJ/mol | 35 kg |
| 80 W thay cho 100 | 28 kg |
| 60 kJ/mol thay cho 50 | 29 kg |
| phần 55 phần trăm thay cho 40 | 48 kg |
| Rich: 117 W, và thực chất 64 phần trăm ở 50 kJ/mol | 65 kg |

Vậy không ai sai cả. Câu nói an toàn là thế này: một người nghỉ ngơi dùng *hàng chục kilôgam ATP trong một ngày, xấp xỉ khối lượng của chính mình*. Khi gặp một con số như vậy, hãy hỏi các giả định của nó trước khi hỏi các chữ số của nó.

::: pitfall
Tiền công cho mỗi mol lớn hơn thì làm *khối lượng nhỏ đi*. Với 30,5 thay cho 50, cũng ngày ấy sẽ cần 57 kilôgam.
:::

## Lượng sẵn có đủ dùng bao lâu?

Tại một thời điểm, trong cơ thể có bao nhiêu ATP? Ta có thể đếm phần lớn nhất, tức các cơ.

::: example ex:m2-02-stock (Lượng ATP sẵn có trong các cơ)
*Bước 1. Cơ.* Ian Janssen và các đồng nghiệp chụp ảnh cơ thể của 468 phụ nữ và đàn ông. Trung bình đàn ông có 33 kilôgam cơ và phụ nữ có 21 [@janssen2000].

*Bước 2. Nước trong cơ.* Ta lấy 0,7 lít cho mỗi kilôgam. Với đàn ông, đó là $33 \times 0.7 = 23$ lít.

*Bước 3. ATP.* Ở \qty{8.2}{mmol/L}, đó là $23 \times 0.0082 = 0.19$ mol, tức 96 gam. Với phụ nữ, cũng các bước ấy cho 0,12 mol, tức 61 gam.

*Bước 4. Thời gian.* Với 69 mol một ngày, tức 0,80 milimol mỗi giây, 0,19 mol đủ dùng $0.19/0.00080 = 240$ giây: bốn phút. Với phụ nữ là hai phút rưỡi.
:::

Hãy cẩn thận với bước cuối. Nó lấy phần của cơ cho cả cơ thể dùng, mà cơ thể không làm được thế. ATP với bốn điện tích hầu như không đi qua màng tế bào. Vậy mỗi tế bào có cái ví riêng, và phải làm đầy nó tại chỗ.

Tập C1 dùng lượng sẵn có khoảng 50 gam. Với 35 kilôgam của ta, mỗi phân tử khi ấy đi 700 vòng một ngày, tức hai phút một vòng.

## Ba tế bào, ba cái ví

Giờ tới lượt bạn đếm.

::: lab lab:m2-02-atp-in-numbers (ATP bằng các con số) {kind=data data=atp-in-cells hazard=0 minutes=45 people=none}
*Câu hỏi.* Nếu không có ATP mới được làm ra, ATP trong một tế bào đủ dùng bao lâu?

*Dự đoán của bạn.* Hãy xếp ba thứ này theo thứ tự, từ thời gian ngắn nhất tới dài nhất, và viết cạnh mỗi thứ một con số bạn đoán: một vi khuẩn đang lớn, bộ não, một hồng cầu.

*Công việc.*

1. Mở `extract/content.csv` và `extract/use.csv` trong thư mục dữ liệu. Mỗi hàng có một BNID, tức số của mục ấy trong cơ sở dữ liệu miễn phí BioNumbers [@milo2010]. Hãy tra ít nhất một mục ở đó và đọc xem mục ấy nói gì về phương pháp.
2. Với mỗi tế bào trong ba tế bào, hãy viết lượng ATP bằng milimol trên lít. Với bộ não, lấy giá trị của một tế bào thần kinh chuột cống.
3. Đổi mỗi tốc độ dùng thành milimol trên lít *trong một giây*. Để ý đơn vị: một hàng tính theo phút, một hàng theo giây và một hàng theo giờ.
4. Lấy lượng có chia cho tốc độ dùng.
5. Hồng cầu có một tốc độ dùng thấp nhất và một tốc độ cao nhất. Hãy tính cả hai thời gian.

*Điều gì có thể sai.* Hãy nhìn vào loài và vào chữ lít. Lượng có và tốc độ dùng có phải của cùng một loài không? Đó là một lít nước trong tế bào, một lít tế bào nguyên hay một lít mô? Nếu sửa cho đúng, thời gian nào trong ba thời gian của bạn sẽ thay đổi nhiều nhất?

*Tiếp theo.* Thư mục còn có một tế bào gan với ba nồng độ của nó. Hãy dùng nó để kiểm tra câu trả lời của bạn cho @chk:m2-02-liver-count.
:::

Hãy làm bài ấy trước khi đọc tiếp. Vi khuẩn *Escherichia coli* sống bằng acetate có \qty{2.6}{mmol/L} và dùng 855 milimol trên lít mỗi phút [@lowry1971; @walsh1984]. Đó là 14 mỗi giây. Lượng sẵn có đủ dùng \qty{0.18}{s}, cỡ thời gian bạn cần để chớp mắt.

Não người dùng 0,080 milimol trên lít mỗi giây [@bernstein2003]. Với lượng có của một tế bào thần kinh chuột cống, 2,59, đó là 32 giây. Ở đây hai loài bị trộn vào nhau, nên hãy nói "khoảng nửa phút" và đừng nói thêm.

Hồng cầu dùng từ 1 tới 2 milimol cho mỗi lít tế bào trong một *giờ* [@lew2017]. Nó có 2,25. Vậy lượng sẵn có đủ dùng một tới hai giờ.

Từ một phần năm giây tới hai giờ: một thừa số hai vạn hoặc hơn. Lượng có thì hầu như không khác nhau. Cả ba tế bào có hai tới ba milimol trong một lít. Cái khác nhau là dòng xe cộ qua lại. Lượng ATP trong một tế bào không cho bạn biết gì về việc nó làm việc vất vả ra sao.

::: check chk:m2-02-rounds
Một tế bào có \qty{5}{mmol/L} ATP và tách \qty{0.5}{mmol/L} mỗi giây. Một vòng mất bao lâu? Trong một giờ, một phân tử đi được bao nhiêu vòng?
:::

::: check chk:m2-02-no-common-purse
Vì sao ATP của một cái chân đang nghỉ không thể nuôi bộ não trong vài phút?
:::
