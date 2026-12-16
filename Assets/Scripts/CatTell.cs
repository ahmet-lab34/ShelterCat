using UnityEngine;

// The cat's "tell": one visible or audible sign of its mood (slide 24).
// Pick one in the Inspector. It changes only the Body child, so the cat's movement is untouched.
[RequireComponent(typeof(Cat))]
public class CatTell : MonoBehaviour
{
    public enum Tell { Colour, Size, Bounce, Sound }

    [SerializeField] Tell tell = Tell.Colour;
    [SerializeField] Transform body;          // the capsule you see
    [SerializeField] AudioSource voice;       // used by the Sound tell
    [SerializeField] AudioClip meow;

    [Header("Tuning")]
    [SerializeField] Color calmColour = Color.white;
    [SerializeField] Color fleeColour = Color.red;
    [SerializeField] float puffedSize = 1.4f;
    [SerializeField] float hopHeight = 0.3f, hopSpeed = 8f;
    [SerializeField] float meowCooldown = 2f;

    Cat cat;
    Renderer rend;
    Vector3 baseScale, basePos;
    Cat.Mood lastMood;
    float nextMeow;

    void Awake()
    {
        cat = GetComponent<Cat>();
        if (voice == null) voice = GetComponent<AudioSource>();
        rend = body.GetComponent<Renderer>();
        baseScale = body.localScale;
        basePos = body.localPosition;
        lastMood = cat.CurrentMood;
    }

    void Update()
    {
        Cat.Mood mood = cat.CurrentMood;
        float fade = 1f - Mathf.Exp(-8f * Time.deltaTime); // smooth change, same speed at any frame rate

        // Colour: white when calm, red when fleeing.
        Color wantColour = (tell == Tell.Colour && mood == Cat.Mood.Flee) ? fleeColour : calmColour;
        rend.material.color = Color.Lerp(rend.material.color, wantColour, fade);

        // Size: puffs up when scared.
        float wantSize = (tell == Tell.Size && mood == Cat.Mood.Flee) ? puffedSize : 1f;
        body.localScale = Vector3.Lerp(body.localScale, baseScale * wantSize, fade);

        // Bounce: hops while it watches you.
        float hop = (tell == Tell.Bounce && mood == Cat.Mood.Watch)
            ? Mathf.Abs(Mathf.Sin(Time.time * hopSpeed)) * hopHeight : 0f;
        body.localPosition = basePos + Vector3.up * hop;

        // Sound: a meow when it notices you (calm -> watching), with a cooldown so it doesn't spam.
        if (tell == Tell.Sound && lastMood == Cat.Mood.Wander && mood == Cat.Mood.Watch
            && Time.time >= nextMeow && voice != null && meow != null)
        {
            voice.pitch = Random.Range(0.9f, 1.15f); // a little variety
            voice.PlayOneShot(meow);
            nextMeow = Time.time + meowCooldown;
        }

        lastMood = mood;
    }
}
