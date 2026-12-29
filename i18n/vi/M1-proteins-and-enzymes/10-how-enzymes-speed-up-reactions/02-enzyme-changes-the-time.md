---
title: Cái mà enzyme thay đổi là thời gian
source: content/M1-proteins-and-enzymes/10-how-enzymes-speed-up-reactions/02-enzyme-changes-the-time.md
source_hash: "5e0c3684"
translator: agent:m1-ch10
reviewed_by: ""
---

Một bát đường đứng trong bếp. Đường có thể cháy với oxygen của không khí thành carbon dioxide và nước, và phản ứng ấy đi xuống dốc với một lượng lớn năng lượng tự do. Vậy mà đường trong bát vẫn là đường. *Xuống dốc* nói một phản ứng có thể đi về đâu. Nó không nói khi nào (Tập F2, Chương 11).

Các phản ứng trong tế bào của bạn sẽ mất bao lâu nếu không có enzyme? Trong một thời gian dài không ai biết. Richard Wolfenden và cộng sự đã đo điều đó, hết phản ứng này tới phản ứng khác.

## Từ nửa phút tới một triệu triệu năm

@fig:m1-10-half-lives cho thấy sáu phản ứng diễn ra trong tế bào của bạn. Với mỗi phản ứng, nó cho [[half-life|thời gian bán huỷ]] trong nước thường ở \qty{25}{°C}, không có enzyme: khoảng thời gian mà sau đó một nửa số phân tử đã phản ứng [@stockbridge2010]. Mỗi bước lớn sang phải là lâu hơn một nghìn lần.

::: figure fig:m1-10-half-lives {fig=m1-10-half-lives width=1 alt="Biểu đồ có trục thời gian từ một phần nghìn giây tới hơn một triệu triệu năm. Sáu chấm cho thời gian bán huỷ khi không có enzyme: bicarbonate 27 giây, ATP và glucose 6 năm, một liên kết peptide 600 năm, fumarate 700 000 năm, OMP 78 triệu năm, một ester phosphate 1,1 triệu triệu năm. Một chấm màu mận cho OMP với enzyme của nó nằm ở 18 phần nghìn giây. Một đường đứt nét đánh dấu tuổi Trái Đất."}
Sáu phản ứng của tế bào trong nước ở \qty{25}{°C}, không có enzyme. Mỗi chấm là một thời gian bán huỷ. Chấm màu mận cho thấy một enzyme làm gì với phản ứng thứ năm. Dữ liệu của Stockbridge và cộng sự, và của Miller và Wolfenden [@stockbridge2010; @miller2002]. Với ATP và glucose, glucose ở \qty{1}{mol/L}.
:::

Phản ứng nhanh nhất cần nửa phút: bicarbonate nhả carbon dioxide. Ngay cả thế cũng quá chậm cho phổi của bạn, vì máu đi qua một phế nang trong khoảng một giây. Phản ứng chậm nhất là nước cắt một phosphate khỏi đường hay protein mang nó. Thời gian bán huỷ của nó là 1,1 triệu triệu năm, hơn hai trăm lần tuổi Trái Đất.

Làm sao ai đó đo được 78 triệu năm? Bạn không chờ. Bạn đun nóng dung dịch. Anna Radzicka và Richard Wolfenden hàn kín orotic acid trong ống thạch anh, đun chúng lên cao hơn nhiều so với nhiệt độ sôi của nước, và đo xem nó mất carbon dioxide nhanh thế nào ở vài nhiệt độ [@radzicka1995]. Hãy vẽ logarit của hằng số tốc độ theo một chia cho nhiệt độ, và các điểm của những ống nóng nằm trên một đường thẳng. [[activation-energy|Năng lượng hoạt hoá]] quyết định độ dốc của nó. Kéo đường ấy xuống tới nhiệt độ phòng rồi đọc tốc độ. Bước cuối này là một đoạn kéo dài, và một sai số ở độ dốc lớn dần trên đường đi. Vậy hãy đọc 78 triệu là "vài chục triệu", chứ không phải là 77 hay 79.

## Sự giúp đỡ lớn tới đâu

Bây giờ là cùng phản ứng ấy với enzyme của nó. Phân tử này tên là orotidine 5'-phosphate, gọi tắt là OMP. Tế bào của bạn làm ra nó trên đường tới hai trong các chữ cái của RNA. Nó phải mất một carbon dioxide để thành chặng tiếp theo. Trong nước nó chờ 78 triệu năm. Trong trung tâm hoạt động của OMP decarboxylase, một nửa số phân tử xong sau 18 mili giây [@miller2002].

::: definition def:m1-10-rate-enhancement (Độ tăng tốc) {lean="none: a ratio of two measured numbers"}
**Độ tăng tốc** của một enzyme là [[rate-constant|hằng số tốc độ]] của phản ứng trong trung tâm hoạt động, chia cho hằng số tốc độ của cùng phản ứng ấy trong nước khi không có enzyme. Cả hai được lấy ở cùng nhiệt độ và cùng pH.
:::

Một hằng số tốc độ bậc một bằng $\ln 2$ chia cho thời gian bán huỷ. Trong tỉ số, $\ln 2$ triệt tiêu. Vậy bạn có thể chia hai thời gian bán huỷ, cái dài cho cái ngắn.

::: example ex:m1-10-omp (Từ 78 triệu năm tới 18 mili giây)
*Bước 1. Đưa cả hai về giây.* Một năm có $3.156 \times 10^{7}$ giây. Vậy thời gian bán huỷ chậm là $78 \times 10^{6} \times 3.156 \times 10^{7} = 2.46 \times 10^{15}$ giây. Cái nhanh là 0,018 giây.

*Bước 2. Chia.* $2.46 \times 10^{15}/0.018 = 1.4 \times 10^{17}$.

*Bước 3. Đọc nó.* Enzyme làm phản ứng nhanh hơn khoảng $10^{17}$ lần.

*Bước 4. Nghi ngờ nó.* Con số thứ nhất đến từ một đường thẳng kéo rất dài. Nếu nó sai ba lần, câu trả lời nằm giữa $5 \times 10^{16}$ và $4 \times 10^{17}$. Luỹ thừa của mười hầu như không nhúc nhích, và cái ta cần chính là luỹ thừa của mười.
:::

Đây là một trong những độ tăng tốc lớn nhất từng biết. Phần lớn enzyme ở dưới mức này rất xa. Hexokinase của nấm men, mà bạn sẽ gặp ở Mục 4, và hai enzyme khác dùng ATP đạt từ $10^{12}$ tới $10^{14}$ [@stockbridge2009].

## Từ một thừa số tới một rào năng lượng

Dù vậy, rào năng lượng không biến mất. Hãy nhớ lại từ Tập F2 rằng tốc độ phụ thuộc dốc đứng thế nào vào rào: hằng số tốc độ chứa thừa số $e^{-E_\mathrm{a}/(RT)}$. Đảo ngược nó lại, và bạn được mức mà rào đã hạ xuống:

$$ \text{drop of the barrier} = RT \ln(\text{rate enhancement}). $$

Nói bằng lời, mức hạ của rào bằng $RT$ nhân với logarit tự nhiên của độ tăng tốc. Hãy thay một thừa số mười vào ở \qty{25}{°C}, với $R = \const{R}$. Ở \qty{298}{K} tích $RT$ là 2478 J cho mỗi mol, và $\ln 10 = 2.303$. Vậy một thừa số mười về tốc độ tốn $2478 \times 2.303 = 5707$ J, tức rào hạ khoảng \qty{5.7}{kJ/mol}. Hãy giữ lấy con số này.

Để kéo rời hai phân tử nước bạn phá một [[hydrogen-bond|liên kết hydrogen]], và việc đó tốn khoảng \qty{20}{kJ/mol}. Một phần tư của nó đã đủ cho một thừa số mười. Những chỗ tiếp xúc yếu làm được việc này.

::: example ex:m1-10-seventeen-steps (Rào đã hạ bao nhiêu?)
OMP decarboxylase có 17 thừa số mười. Vậy rào của nó thấp hơn $17 \times 5.7 = 97$ kJ cho mỗi mol.

Một liên kết giữa hai nguyên tử carbon giữ khoảng 350 kJ cho mỗi mol. Vậy enzyme hạ rào chưa tới một phần ba của một liên kết, và tiết kiệm 78 triệu năm.

Hãy lật ngược lại. Một enzyme mất một chỗ tiếp xúc đáng giá \qty{5.7}{kJ/mol} ở đỉnh rào thì chậm đi mười lần. Những năng lượng nhỏ là lớn khi tính ra thời gian.
:::

## So cái giống với cái giống

Ở đây có một cái bẫy. Nhiều sách viết rằng urea trong nước có thời gian bán huỷ khoảng 40 năm ở \qty{25}{°C}, rồi chia cho phần nghìn giây của urease. Con số 40 năm là đúng. Nhưng khi urea tự rã ra, nó không phản ứng với nước. Nó ném ra một ammonia và để lại một phân tử khác [@callahan2005]. Còn enzyme làm cho urea phản ứng với nước, và đó là một phản ứng khác.

Không có enzyme, phản ứng này chậm tới mức bị phản ứng kia che khuất. Vì thế độ tăng tốc của urease lớn hơn mức mà 40 năm gợi ra, và giá trị thật của nó chưa ai biết. Vậy với mỗi con số như thế hãy hỏi: nhanh hơn *cái gì*, và đó có phải là cùng một phản ứng không?

## Chậm thì có ích

Những thời gian bán huỷ dài không phải là một lỗi để enzyme sửa. Các chuỗi protein của bạn có thể bị chính thứ nước mà chúng bơi trong đó cắt đứt, và phản ứng ấy đi xuống dốc. Với thời gian bán huỷ 600 năm cho mỗi liên kết, một protein làm việc được nhiều ngày hay nhiều tuần trước khi nước làm hại nó. ATP và glucose có thể trôi cạnh nhau nhiều năm.

Vậy tế bào đầy những phản ứng *có thể* chạy mà không chạy. Một enzyme cho một phản ứng trong số đó chạy, ở một chỗ. Nếu phản ứng nào cũng nhanh mà không cần giúp, sẽ chẳng có gì để bật hay tắt.

::: check chk:m1-10-half-life-ratio
Một phản ứng bịa ra có thời gian bán huỷ 30 năm trong nước và 0,1 giây trong một trung tâm hoạt động. Độ tăng tốc lớn bao nhiêu, tính tới một luỹ thừa của mười?
:::

::: check chk:m1-10-barrier-from-factor
Một enzyme làm phản ứng của nó nhanh hơn một triệu lần ở \qty{25}{°C}. Rào đã hạ bao nhiêu?
:::

::: check chk:m1-10-hot-tubes
Vì sao các nhà hoá học phải đun nóng các ống, và họ phải tin điều gì khi đưa ra một giá trị cho \qty{25}{°C}?
:::
