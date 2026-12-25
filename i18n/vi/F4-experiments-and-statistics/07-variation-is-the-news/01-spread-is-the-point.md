---
title: Độ trải là điều cốt yếu
source: content/F4-experiments-and-statistics/07-variation-is-the-news/01-spread-is-the-point.md
source_hash: 2299fb3b
translator: agent:f4-ch07
reviewed_by: ""
---

Đây là chiều dài của năm lá từ một cây, tính bằng xentimét: 8, 9, 10, 11, 12. Trung bình là \qty{10}{cm}. Nếu bạn chỉ báo cáo trung bình, bạn trao một con số và vứt đi năm. Bạn mất sự thật rằng lá ngắn nhất là \qty{8}{cm} và lá dài nhất \qty{12}{cm}, rằng các lá trải qua bốn xentimét, rằng chúng nằm khá đều quanh giá trị giữa. Với một đống lá điều đó có thể không quan trọng. Với một nhà sinh học nó thường quan trọng, vì độ trải của một nhóm sống mang thông điệp riêng của nó.

Hãy xét hai khu rừng. Ở khu thứ nhất, lá sồi tụ chặt quanh \qty{10}{cm}, gần như tất cả nằm giữa \qty{9}{cm} và \qty{11}{cm}. Ở khu thứ hai, lá sồi cũng trung bình \qty{10}{cm}, nhưng chúng chạy từ \qty{4}{cm} đến \qty{16}{cm}. Hai khu rừng có cùng chiều dài lá trung bình và không thể khác nhau hơn. Khu thứ nhất đồng nhất, có lẽ một dòng vô tính, có lẽ một tập điều kiện mọc ổn định. Khu thứ hai đa dạng, có lẽ một pha trộn cây non và cây già, hay nắng và bóng. Trung bình giấu khác biệt này hoàn toàn. Chỉ độ trải mới cho thấy nó, như trong @fig:f4-07-same-mean-different-spread.

::: figure fig:f4-07-same-mean-different-spread {fig=f4-07-same-mean-different-spread width=0.85 alt="Hai biểu đồ tần suất xếp chồng, cả hai cùng tâm ở một giá trị trung bình được đánh dấu bằng một đường thẳng đứng đứt nét. Biểu đồ trên cao và hẹp, với gần như tất cả các cột gần trung bình, và được ghi nhãn một nhóm chặt. Biểu đồ dưới thấp và rộng, với các cột trải xa về trái và phải của cùng trung bình, và được ghi nhãn một nhóm đa dạng. Một ghi chú đọc cùng trung bình, khác độ trải, và riêng trung bình không thể phân biệt hai nhóm."}
Hai nhóm có cùng trung bình. Nhóm trên chặt, nhóm dưới đa dạng. Trung bình không phân biệt được chúng, nên một báo cáo chỉ cho trung bình vứt đi một khác biệt thật giữa hai nhóm.
:::

Độ trải cũng đặt thang để phán xét một khác biệt. Giả sử một loại phân bón mới nâng chiều dài lá trung bình lên \qty{2}{cm}. Đó có phải một tác dụng lớn? Bạn không thể nói từ riêng \qty{2}{cm}. Nếu lá loại này chỉ biến thiên nửa xentimét từ cái này sang cái kia, một dịch chuyển hai xentimét đưa cả nhóm ra hẳn khỏi chỗ cũ, và phân bón đã làm điều gì đó rõ ràng. Nếu các lá đã biến thiên năm xentimét từ cái này sang cái kia, một dịch chuyển hai xentimét lọt thỏm trong tán xạ thông thường, và bạn sẽ chật vật để thấy nó. Cùng \qty{2}{cm} đó đọc ra một tác dụng mạnh so với một nhóm chặt và một tác dụng yếu so với một nhóm đa dạng. Đây là vì sao mọi chương sau của sách này đo một tác dụng so với độ trải, chứ không bao giờ tự thân nó.

::: check chk:f4-07-two-woods
Hai ao chứa ếch có cùng khối lượng thân trung bình, \qty{30}{g}. Ở ao A khối lượng chạy từ \qty{28}{g} đến \qty{32}{g}. Ở ao B chúng chạy từ \qty{10}{g} đến \qty{50}{g}. Ao nào chứa ếch đa dạng hơn, và nêu một điều về ao B mà riêng trung bình sẽ giấu đi.
:::

Thước đo độ trải đầu tiên ai cũng với lấy là khoảng biến thiên, khoảng cách từ giá trị nhỏ nhất đến lớn nhất. Với năm lá nó chạy từ \qty{8}{cm} đến \qty{12}{cm}, một khoảng biến thiên \qty{4}{cm}. Khoảng biến thiên dễ tính và dễ hình dung, và nó có một yếu điểm tệ: nó dựa vào hai số đo xa nhất và lờ đi mọi thứ ở giữa. Thêm một lá dài bất thường, có lẽ một lá từ cành thấp bắt được nắng, và khoảng biến thiên nhảy lên, dù phần lớn lá chẳng hề đổi. Một thước đo mà một giá trị lạ đơn lẻ có thể hất tung là một tóm tắt kém của cả nhóm. Bạn muốn một thước đo lắng nghe mọi số đo, không chỉ hai số ở hai đầu.

Thước đo ấy là thứ phần còn lại của chương dựng lên. Nó hỏi một câu hỏi rõ ràng với dữ liệu: trung bình thì một số đo nằm xa trung bình bao nhiêu? Một nhóm mà mọi thành viên nằm gần trung bình thì chặt, và con số sẽ nhỏ. Một nhóm mà các thành viên nằm xa trung bình thì đa dạng, và con số sẽ lớn. Mỗi số đo có tiếng nói, vì mỗi số đo có một khoảng cách tới trung bình. Mục sau biến câu hỏi rõ ràng ấy thành số học.

::: check chk:f4-07-range-weak
Bạn đo chiều cao của chín cây, tất cả gần \qty{20}{cm}, và tính một khoảng biến thiên. Một cây thứ mười, do nhầm lẫn mọc trong đất giàu hơn, cao tới \qty{40}{cm}. Điều gì xảy ra với khoảng biến thiên khi bạn thêm cây thứ mười, và vì sao điều này cho thấy khoảng biến thiên là một thước đo yếu về độ trải của chín cây đầu?
:::
